#!/usr/bin/env python3
"""Common-byte scorer, task-budget comparison, model sizes and a lossless
round trip for a base / post-trained / smaller-model comparison.

Usage (each step writes JSON into results/; `table` assembles results.csv):

    python score.py loss        # teacher-forced bits per original byte
    python score.py tasks       # GSM8K accuracy at several inference budgets
    python score.py traces      # code length of the GSM8K answers under three trace agreements
    python score.py sizes       # serialized and compressed model sizes
    python score.py roundtrip   # arithmetic-coded bitstream, decode, hash check
    python score.py table       # results.csv + break-even volumes
    python score.py all

Tested with Python 3.12, torch 2.9.1+cu128, transformers 5.20.2, huggingface_hub 2.3.0
on one RTX 3060 (12 GB), with HF_HUB_OFFLINE=1 and the pinned revisions in MODELS
already cached.  Models are loaded in float32.  The arithmetic coder needs the
encoder and decoder to compute bit-identical distributions, which holds for the
same hardware, libraries and call sequence; `tasks` regenerates identical greedy
texts under the same batch layout.
"""
import argparse
import hashlib
import json
import math
import os
import random
import re
import sys
import time
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
RES = HERE / "results"

MODELS = {
    "qwen2.5-0.5b-base": ("Qwen/Qwen2.5-0.5B", "060db6499f32faf8b98477b0a26969ef7d8b9987"),
    "qwen2.5-0.5b-instruct": ("Qwen/Qwen2.5-0.5B-Instruct", "7ae557604adf67be50417f59c2c2f167def9a775"),
    "smollm2-135m-base": ("HuggingFaceTB/SmolLM2-135M", "93efa2f097d58c2a74874c7e644dbc9b0cee75a2"),
}
HELDOUT = ["check_heat_flatness_3d.py", "check_rooted_tree_coefficients.py",
           "check_action_scale_zoom.py", "three-dimensional-heat-flatness.md"]
CHUNK_BYTES = 4096          # context reset at every chunk boundary
N_TASKS = 200               # first 200 GSM8K test problems
BUDGETS = {                 # name -> (prompt style, max_new_tokens)
    "direct": ("fewshot_direct", 12),
    "cot128": ("fewshot_cot", 128),
    "cot512": ("fewshot_cot", 512),
    "chat_cot512": ("chat_cot", 512),   # post-trained model only, native chat template
}
PREC = 24                   # arithmetic-coder frequency precision (bits)
SEED = 20261122


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def load(name, device):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    repo, rev = MODELS[name]
    tok = AutoTokenizer.from_pretrained(repo, revision=rev)
    model = AutoModelForCausalLM.from_pretrained(repo, revision=rev, dtype=torch.float32).to(device)
    model.eval()
    return tok, model


def prefix_id(tok):
    """Single document-boundary token used as the reset context; it is never scored.
    All three models have "<|endoftext|>" (Qwen id 151643, SmolLM2 id 0); the base and
    post-trained Qwen checkpoints therefore see the same context."""
    t = tok.convert_tokens_to_ids("<|endoftext|>")
    if t is None or t == tok.unk_token_id:
        t = tok.bos_token_id if tok.bos_token_id is not None else tok.eos_token_id
    return int(t)


# ----------------------------------------------------------------- corpus
def corpus_chunks():
    """Documents -> byte chunks of at most CHUNK_BYTES, split after a newline."""
    chunks = []
    for fn in HELDOUT:
        b = (DATA / "heldout" / fn).read_bytes()
        start = 0
        while start < len(b):
            end = min(start + CHUNK_BYTES, len(b))
            if end < len(b):
                nl = b.rfind(b"\n", start, end)
                if nl > start:
                    end = nl + 1
            chunks.append({"doc": fn, "start": start, "bytes": b[start:end]})
            start = end
    return chunks


def corpus_manifest():
    files = {fn: sha256_bytes((DATA / "heldout" / fn).read_bytes()) for fn in HELDOUT}
    allb = b"".join((DATA / "heldout" / fn).read_bytes() for fn in HELDOUT)
    return {"files": files, "concat_sha256": sha256_bytes(allb), "bytes": len(allb)}


def encode_chunk(tok, text):
    ids = tok(text, add_special_tokens=False)["input_ids"]
    assert tok.decode(ids, clean_up_tokenization_spaces=False) == text, "tokenizer is not lossless on chunk"
    return ids


# ----------------------------------------------------------------- loss
def cmd_loss(args):
    import torch
    chunks = corpus_chunks()
    out = {"manifest": corpus_manifest(), "chunk_bytes": CHUNK_BYTES, "models": {}}
    for name in args.models:
        tok, model = load(name, args.device)
        p0 = prefix_id(tok)
        per_chunk = []
        ntok = 0
        with torch.no_grad():
            for ch in chunks:
                text = ch["bytes"].decode("utf-8")
                ids = encode_chunk(tok, text)
                x = torch.tensor([[p0] + ids], device=args.device)
                logp = torch.log_softmax(model(x).logits[0, :-1].float(), dim=-1)
                lp = logp.gather(1, x[0, 1:, None])[:, 0]
                bits = float(-lp.sum() / math.log(2))
                per_chunk.append({"doc": ch["doc"], "start": ch["start"], "nbytes": len(ch["bytes"]),
                                  "ntokens": len(ids), "bits": bits})
                ntok += len(ids)
        total_bits = sum(c["bits"] for c in per_chunk)
        nbytes = sum(c["nbytes"] for c in per_chunk)
        out["models"][name] = {"revision": MODELS[name][1], "prefix_token_id": p0,
                               "tokens": ntok, "bits": total_bits, "bytes": nbytes,
                               "bits_per_byte": total_bits / nbytes, "chunks": per_chunk}
        print(f"{name}: {total_bits:.0f} bits over {nbytes} bytes = {total_bits / nbytes:.4f} bits/byte "
              f"({ntok} tokens, {len(per_chunk)} chunks)")
        del model
        torch.cuda.empty_cache()
    RES.mkdir(exist_ok=True)
    (RES / "loss.json").write_text(json.dumps(out, indent=1))


def paired_bootstrap(a_chunks, b_chunks, n=10000, seed=SEED):
    """Difference in bits/byte (b - a) with a chunk bootstrap 95% interval."""
    rng = random.Random(seed)
    m = len(a_chunks)
    da = [c["bits"] for c in a_chunks]
    db = [c["bits"] for c in b_chunks]
    nb = [c["nbytes"] for c in a_chunks]
    point = (sum(db) - sum(da)) / sum(nb)
    stats = []
    for _ in range(n):
        idx = [rng.randrange(m) for _ in range(m)]
        stats.append((sum(db[i] for i in idx) - sum(da[i] for i in idx)) / sum(nb[i] for i in idx))
    stats.sort()
    return point, stats[int(0.025 * n)], stats[int(0.975 * n)]


# ----------------------------------------------------------------- tasks
def gsm_answer(s):
    return s.split("####")[-1].strip().replace(",", "")


def clean_rationale(s):
    body, ans = s.split("####")
    body = re.sub(r"<<[^>]*>>", "", body).strip()
    return f"{body}\nThe answer is {ans.strip()}."


def build_prompt(style, q, tok):
    shots = [json.loads(l) for l in (DATA / "gsm8k" / "train_first4.jsonl").read_text().splitlines()]
    if style == "fewshot_direct":
        head = "".join(f"Question: {s['question']}\nAnswer: {gsm_answer(s['answer'])}\n\n" for s in shots)
        return head + f"Question: {q}\nAnswer:"
    if style == "fewshot_cot":
        head = "".join(f"Question: {s['question']}\nAnswer: {clean_rationale(s['answer'])}\n\n" for s in shots)
        return head + f"Question: {q}\nAnswer:"
    if style == "chat_cot":
        msgs = [{"role": "user", "content": q + "\nPlease reason step by step, and put your final answer within \\boxed{}."}]
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    raise ValueError(style)


NUM = re.compile(r"-?\d[\d,]*\.?\d*")


def extract(text):
    m = re.search(r"\\boxed\{([^}]*)\}", text)
    if m:
        cand = NUM.findall(m.group(1))
        if cand:
            return cand[-1].replace(",", "").rstrip(".")
    m = re.search(r"The answer is\s*\$?\s*(-?[\d,]*\.?\d+)", text)
    if m:
        return m.group(1).replace(",", "").rstrip(".")
    cand = NUM.findall(text)
    return cand[-1].replace(",", "").rstrip(".") if cand else None


def same_number(a, b):
    try:
        return a is not None and abs(float(a) - float(b)) < 1e-6
    except ValueError:
        return False


def n_params(model):
    return sum(p.numel() for p in model.parameters())


def cmd_tasks(args):
    import torch
    probs = [json.loads(l) for l in (DATA / "gsm8k" / "test_first200.jsonl").read_text().splitlines()][:args.n]
    out = {"n_tasks": len(probs), "test_sha256": sha256_bytes((DATA / "gsm8k" / "test_first200.jsonl").read_bytes()),
           "rows": {}}
    for name in args.models:
        tok, model = load(name, args.device)
        tok.padding_side = "left"
        if tok.pad_token_id is None:
            tok.pad_token = tok.eos_token
        N = n_params(model)
        for bname, (style, max_new) in BUDGETS.items():
            if style == "chat_cot" and "instruct" not in name:
                continue
            prompts = [build_prompt(style, p["question"], tok) for p in probs]
            correct, gen_tokens, prompt_tokens, records = 0, 0, 0, []
            t0 = time.time()
            bs = args.batch
            for i in range(0, len(prompts), bs):
                enc = tok(prompts[i:i + bs], return_tensors="pt", padding=True, add_special_tokens=False).to(args.device)
                with torch.no_grad():
                    gen = model.generate(**enc, max_new_tokens=max_new, do_sample=False,
                                         stop_strings=(["Question:", "\n\n"] if style.startswith("fewshot") else ["Question:"]),
                                         tokenizer=tok,
                                         pad_token_id=tok.pad_token_id)
                for j in range(gen.shape[0]):
                    plen = int(enc["attention_mask"][j].sum())
                    new = gen[j, enc["input_ids"].shape[1]:].tolist()
                    # count generated tokens up to and including the first EOS/pad
                    k = len(new)
                    for t_i, t in enumerate(new):
                        if t in (tok.pad_token_id, tok.eos_token_id):
                            k = t_i + 1
                            break
                    text = tok.decode(new[:k], skip_special_tokens=True).split("Question:")[0]
                    if style.startswith("fewshot"):
                        text = text.split("\n\n")[0]
                    pred = extract(text)
                    gold = gsm_answer(probs[i + j]["answer"])
                    ok = same_number(pred, gold)
                    correct += ok
                    gen_tokens += k
                    prompt_tokens += plen
                    records.append({"i": i + j, "pred": pred, "gold": gold, "ok": bool(ok), "gen_tokens": k,
                                    "text": text})
            dt = time.time() - t0
            row = {"budget": bname, "style": style, "max_new_tokens": max_new, "n": len(probs),
                   "correct": correct, "accuracy": correct / len(probs),
                   "prompt_tokens": prompt_tokens, "generated_tokens": gen_tokens,
                   "flops_est": 2 * N * (prompt_tokens + gen_tokens), "wall_s": dt, "records": records}
            out["rows"][f"{name}|{bname}"] = row
            print(f"{name} {bname}: {correct}/{len(probs)} = {correct / len(probs):.3f}; "
                  f"{gen_tokens} generated tokens, {prompt_tokens} prompt tokens, {dt:.0f}s")
        del model
        torch.cuda.empty_cache()
    (RES / args.tasks_out).write_text(json.dumps(out, indent=1))


# ----------------------------------------------------------------- traces
def cond_bits(model, p0, ctx_ids, tgt_ids, device, torch):
    """Bits of tgt_ids given [p0] + ctx_ids (teacher forced); context is never scored."""
    x = torch.tensor([[p0] + ctx_ids + tgt_ids], device=device)
    with torch.no_grad():
        logp = torch.log_softmax(model(x).logits[0, :-1].float(), dim=-1)
    lp = logp.gather(1, x[0, 1:, None])[:, 0][len(ctx_ids):]
    return float(-lp.sum() / math.log(2))


def cmd_traces(args):
    """Code length of the GSM8K answers under three trace agreements (budget cot512 traces).

    The target is always the gold number " <gold>"; everything before it is context.
    no_trace    : bits(" <gold>" | direct few-shot prompt ending "Answer:")    -- only the answer is sent
    ref_trace   : bits(" <reference rationale>\nThe answer is" | CoT prompt) + bits(" <gold>" | prompt, rationale)
                  -- the trace is part of the message and is paid for
    own_trace   : bits(" <gold>" | CoT prompt, greedy cot512 trace up to "The answer is")
                  -- trace regenerated by the decoder at zero bits and generated-token compute;
                  only items whose greedy trace contains "The answer is"
    ref_bits_per_byte (reference trace + answer over its bytes) is the teacher-forced loss on the task data.
    """
    import torch
    probs = [json.loads(l) for l in (DATA / "gsm8k" / "test_first200.jsonl").read_text().splitlines()][:args.n]
    tasks = json.loads((RES / "tasks.json").read_text())
    out = {"n_tasks": len(probs), "models": {}}
    for name in args.models:
        tok, model = load(name, args.device)
        p0 = prefix_id(tok)
        recs = {r["i"]: r for r in tasks["rows"][f"{name}|cot512"]["records"]}
        agg = {"no_trace_bits": 0.0, "ref_trace_bits": 0.0, "ref_answer_bits": 0.0, "ref_bytes": 0,
               "own_items": 0, "own_answer_bits": 0.0, "own_trace_tokens": 0,
               "own_items_no_trace_bits": 0.0, "own_items_ref_answer_bits": 0.0}
        items = []
        for i, p in enumerate(probs):
            gold = gsm_answer(p["answer"])
            enc = lambda s: tok(s, add_special_tokens=False)["input_ids"]
            # direct: no trace
            nb = cond_bits(model, p0, enc(build_prompt("fewshot_direct", p["question"], tok)), enc(" " + gold),
                           args.device, torch)
            # reference trace, transmitted
            ctx = enc(build_prompt("fewshot_cot", p["question"], tok))
            body = clean_rationale(p["answer"]).rsplit("\nThe answer is", 1)[0]
            tr_ids, ans_ids = enc(" " + body + "\nThe answer is"), enc(" " + gold)
            tb = cond_bits(model, p0, ctx, tr_ids, args.device, torch)
            ab = cond_bits(model, p0, ctx + tr_ids, ans_ids, args.device, torch)
            agg["no_trace_bits"] += nb
            agg["ref_trace_bits"] += tb
            agg["ref_answer_bits"] += ab
            agg["ref_bytes"] += len((" " + body + "\nThe answer is " + gold).encode("utf-8"))
            item = {"i": i, "no_trace_bits": nb, "ref_trace_bits": tb, "ref_answer_bits": ab}
            # own greedy trace, regenerated by the decoder
            text = recs[i]["text"]
            j = text.rfind("The answer is")
            if j >= 0:
                own_ids = enc(text[:j + len("The answer is")])
                ob = cond_bits(model, p0, ctx + own_ids, enc(" " + gold), args.device, torch)
                agg["own_items"] += 1
                agg["own_answer_bits"] += ob
                agg["own_trace_tokens"] += len(own_ids)
                agg["own_items_no_trace_bits"] += nb
                agg["own_items_ref_answer_bits"] += ab
                item["own_answer_bits"] = ob
            items.append(item)
        agg["ref_bits_per_byte"] = (agg["ref_trace_bits"] + agg["ref_answer_bits"]) / agg["ref_bytes"]
        out["models"][name] = {**agg, "items": items}
        print(name, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in agg.items()})
        del model
        torch.cuda.empty_cache()
    (RES / "traces.json").write_text(json.dumps(out, indent=1))


# ----------------------------------------------------------------- sizes
def snapshot_dir(name):
    from huggingface_hub import snapshot_download
    repo, rev = MODELS[name]
    return Path(snapshot_download(repo, revision=rev, allow_patterns=["*.json", "*.safetensors", "*.txt"]))


def cmd_sizes(args):
    out = {}
    for name in args.models:
        d = snapshot_dir(name)
        weights = sorted(d.glob("*.safetensors"))
        tokfiles = [p for p in d.iterdir() if p.name in ("tokenizer.json", "vocab.json", "merges.txt",
                                                         "tokenizer_config.json")]
        cfg = [p for p in d.iterdir() if p.name in ("config.json", "generation_config.json")]
        wbytes = sum(p.stat().st_size for p in weights)
        comp = 0
        h = hashlib.sha256()
        for p in weights:
            co = zlib.compressobj(6)
            with open(p, "rb") as f:
                while True:
                    blk = f.read(1 << 24)
                    if not blk:
                        break
                    h.update(blk)
                    comp += len(co.compress(blk))
            comp += len(co.flush())
        tbytes = sum(p.stat().st_size for p in tokfiles)
        tcomp = sum(len(zlib.compress(p.read_bytes(), 9)) for p in tokfiles)
        cbytes = sum(p.stat().st_size for p in cfg)
        meta = json.loads((d / "config.json").read_text())
        out[name] = {"revision": MODELS[name][1], "weights_sha256": h.hexdigest(),
                     "dtype": meta.get("torch_dtype") or meta.get("dtype"),
                     "weights_bytes": wbytes, "weights_zlib6_bytes": comp,
                     "tokenizer_bytes": tbytes, "tokenizer_zlib9_bytes": tcomp, "config_bytes": cbytes,
                     "decoder_script_bytes": (HERE / "score.py").stat().st_size,
                     "decoder_script_zlib9_bytes": len(zlib.compress((HERE / "score.py").read_bytes(), 9))}
        print(name, out[name])
    (RES / "sizes.json").write_text(json.dumps(out, indent=1))


# ----------------------------------------------------------------- round trip
def freqs_from_logits(logits, torch):
    """Quantize a distribution to integer frequencies summing to 2**PREC.
    Every token keeps frequency >= 1; the remainder goes to the argmax."""
    T = 1 << PREC
    V = logits.shape[-1]
    p = torch.softmax(logits.double(), dim=-1)
    f = torch.floor(p * (T - V)).long() + 1
    f[int(torch.argmax(p))] += T - int(f.sum())
    return f


class Stepper:
    """Incremental next-token distributions; identical call sequence in encoder and decoder."""

    def __init__(self, model, device, torch):
        self.m, self.dev, self.torch = model, device, torch

    def start(self, tok0):
        out = self.m(self.torch.tensor([[tok0]], device=self.dev), use_cache=True)
        self.past = out.past_key_values
        return out.logits[0, -1].float()

    def step(self, t):
        out = self.m(self.torch.tensor([[t]], device=self.dev), past_key_values=self.past, use_cache=True)
        self.past = out.past_key_values
        return out.logits[0, -1].float()


def ac_encode(symbols, model, p0, device, torch):
    """Exact arithmetic coding with Python integers. Interval [L, L+W) / 2**(PREC*n)."""
    st = Stepper(model, device, torch)
    L, W = 0, 1
    logits = st.start(p0)
    ideal = 0.0
    for s in symbols:
        f = freqs_from_logits(logits, torch)
        cdf = torch.cumsum(f, 0)
        fs = int(f[s])
        cum = int(cdf[s]) - fs
        ideal += -math.log2(fs / (1 << PREC))
        L = (L << PREC) + W * cum
        W = W * fs
        logits = st.step(s)
    n = len(symbols)
    D = PREC * n
    # shortest k-bit m with L <= m * 2**(D-k) < L + W
    k = max(0, D - (W.bit_length() - 1)) + 1
    while True:
        shift = D - k
        if shift >= 0:
            m = -(-L >> shift)            # ceil(L / 2**shift)
            if (m << shift) < L + W:
                break
        else:
            m = -(-(L << -shift) // 1)
            if m < ((L + W) << -shift):
                break
        k += 1
    return m, k, ideal


def ac_decode(m, k, n, model, p0, device, torch):
    st = Stepper(model, device, torch)
    L, W = 0, 1
    logits = st.start(p0)
    out = []
    for i in range(n):
        f = freqs_from_logits(logits, torch)
        cdf = torch.cumsum(f, 0)
        # target = floor((m * 2**(PREC*(i+1)-k) - L * 2**PREC) / W), in exact integers
        e = PREC * (i + 1) - k
        ep, en = max(e, 0), max(-e, 0)
        target = ((m << ep) - (L << (PREC + en))) // (W << en)
        s = int(torch.searchsorted(cdf, torch.tensor([target], device=cdf.device), right=True)[0])
        cum = int(cdf[s - 1]) if s > 0 else 0
        fs = int(f[s])
        L = (L << PREC) + W * cum
        W = W * fs
        out.append(s)
        logits = st.step(s)
    return out


def cmd_roundtrip(args):
    import torch
    chunks = corpus_chunks()
    if args.max_chunks:
        chunks = chunks[:args.max_chunks]
    f = RES / "roundtrip.json"
    out = json.loads(f.read_text()) if f.exists() else {}      # keep models not rerun
    for name in args.models:
        tok, model = load(name, args.device)
        p0 = prefix_id(tok)
        bits, ideal, nbytes, ok_all = 0, 0.0, 0, True
        t0 = time.time()
        recon = []
        with torch.no_grad():
            for ch in chunks:
                text = ch["bytes"].decode("utf-8")
                ids = encode_chunk(tok, text)
                m, k, idl = ac_encode(ids, model, p0, args.device, torch)
                dec = ac_decode(m, k, len(ids), model, p0, args.device, torch)
                rec = tok.decode(dec, clean_up_tokenization_spaces=False).encode("utf-8")
                ok_all &= (rec == ch["bytes"])
                recon.append(rec)
                # per chunk: k payload bits + 32-bit token count header
                bits += k + 32
                ideal += idl
                nbytes += len(ch["bytes"])
        orig = b"".join(ch["bytes"] for ch in chunks)
        out[name] = {"prefix_token_id": p0, "chunks": len(chunks), "bytes": nbytes, "stream_bits": bits,
                     "ideal_quantized_bits": ideal, "bits_per_byte": bits / nbytes,
                     "roundtrip_ok": bool(ok_all) and sha256_bytes(b"".join(recon)) == sha256_bytes(orig),
                     "orig_sha256": sha256_bytes(orig), "seconds": time.time() - t0}
        print(name, out[name])
        f.write_text(json.dumps(out, indent=1))
        del model
        torch.cuda.empty_cache()


# ----------------------------------------------------------------- table
def model_cost_bits(sz):
    """Bits to transmit the predictor: zlib-6 bf16 weights, zlib-9 tokenizer, raw config, zlib-9 decoder script."""
    return 8 * (sz["weights_zlib6_bytes"] + sz["tokenizer_zlib9_bytes"] + sz["config_bytes"]
                + sz["decoder_script_zlib9_bytes"])


REFERENCE = {"qwen2.5-0.5b-base": "smollm2-135m-base", "qwen2.5-0.5b-instruct": "qwen2.5-0.5b-base"}
TRACE = {"direct": "no trace", "cot128": "greedy trace regenerated by decoder (0 bits; compute counted)",
         "cot512": "greedy trace regenerated by decoder (0 bits; compute counted)",
         "chat_cot512": "greedy trace regenerated by decoder (0 bits; compute counted)"}


def cmd_table(args):
    import csv
    loss = json.loads((RES / "loss.json").read_text())
    tasks = json.loads((RES / "tasks.json").read_text())
    sizes = json.loads((RES / "sizes.json").read_text())
    rt = json.loads((RES / "roundtrip.json").read_text()) if (RES / "roundtrip.json").exists() else {}
    L = loss["models"]
    rows = []
    for key, r in tasks["rows"].items():
        name, budget = key.split("|")
        lm, sz = L[name], sizes[name]
        model_bits = model_cost_bits(sz)
        ref = REFERENCE.get(name)
        if ref:
            saving = (L[ref]["bits"] - lm["bits"]) / lm["bytes"]
            dB = model_bits - model_cost_bits(sizes[ref])
            be = f"{dB / saving:.4e}" if saving > 0 else "none (no saving)"
        else:
            be = ""
        rows.append({
            "model": name, "revision": MODELS[name][1][:12], "budget": budget,
            "max_new_tokens": r["max_new_tokens"], "n_tasks": r["n"], "correct": r["correct"],
            "accuracy": round(r["accuracy"], 4),
            "acc_se": round(math.sqrt(r["accuracy"] * (1 - r["accuracy"]) / r["n"]), 4),
            "generated_tokens": r["generated_tokens"], "prompt_tokens": r["prompt_tokens"],
            "inference_flops_est": f"{r['flops_est']:.3e}",
            "heldout_bytes": lm["bytes"], "heldout_tokens": lm["tokens"],
            "data_bits_per_byte": round(lm["bits_per_byte"], 5),
            "data_code_bytes": round(lm["bits"] / 8),
            "weights_bytes_bf16": sz["weights_bytes"], "weights_zlib6_bytes": sz["weights_zlib6_bytes"],
            "tokenizer_zlib9_bytes": sz["tokenizer_zlib9_bytes"],
            "model_code_bytes": round(model_bits / 8),
            "total_code_bytes": round(lm["bits"] / 8 + model_bits / 8),
            "ac_stream_bits_per_byte": round(rt[name]["bits_per_byte"], 5) if name in rt else "",
            "ac_total_code_bytes": round(rt[name]["stream_bits"] / 8 + model_bits / 8) if name in rt else "",
            "roundtrip_ok": rt[name]["roundtrip_ok"] if name in rt else "missing",
            "break_even_ref": ref or "", "break_even_bytes": be,
            "trace_accounting": TRACE[budget], "token_probabilities": "available (open weights)",
            "provenance": "measured (this run)",
        })
    with open(HERE / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    # paired loss differences and break-even volumes
    pairs = [("smollm2-135m-base", "qwen2.5-0.5b-base"), ("qwen2.5-0.5b-base", "qwen2.5-0.5b-instruct")]
    summ = {}
    for a, b in pairs:
        pt, lo, hi = paired_bootstrap(L[a]["chunks"], L[b]["chunks"])
        dB = model_cost_bits(sizes[b]) - model_cost_bits(sizes[a])
        db_save = -pt   # saving per byte when switching a -> b
        be = dB / db_save if db_save > 0 else None
        summ[f"{a} -> {b}"] = {"delta_bits_per_byte(b-a)": pt, "ci95": [lo, hi], "delta_model_bits": dB,
                               "saving_bits_per_byte": db_save,
                               "break_even_bytes": be}
        print(f"{a} -> {b}: d(bits/byte) = {pt:+.4f} [{lo:+.4f}, {hi:+.4f}], dB = {dB:.3e} bits, "
              f"break-even = {('%.3e bytes' % be) if be else 'none (no saving)'}")
    # paired task differences (same problems)
    def acc_diff(k1, k2):
        r1 = {x["i"]: x["ok"] for x in tasks["rows"][k1]["records"]}
        r2 = {x["i"]: x["ok"] for x in tasks["rows"][k2]["records"]}
        d = [int(r2[i]) - int(r1[i]) for i in r1]
        m = sum(d) / len(d)
        sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1)) if len(d) > 1 else 0
        return m, sd / math.sqrt(len(d))
    task_pairs = {}
    for k1, k2 in [("qwen2.5-0.5b-base|direct", "qwen2.5-0.5b-base|cot512"),
                   ("qwen2.5-0.5b-instruct|direct", "qwen2.5-0.5b-instruct|cot512"),
                   ("qwen2.5-0.5b-base|cot128", "qwen2.5-0.5b-base|cot512"),
                   ("qwen2.5-0.5b-base|cot512", "qwen2.5-0.5b-instruct|cot512"),
                   ("qwen2.5-0.5b-base|cot512", "qwen2.5-0.5b-instruct|chat_cot512")]:
        if k1 in tasks["rows"] and k2 in tasks["rows"]:
            m, se = acc_diff(k1, k2)
            task_pairs[f"{k2} minus {k1}"] = {"accuracy_diff": m, "se": se}
            print(f"{k2} minus {k1}: {m:+.3f} +- {se:.3f}")
    trace_summary = {}
    if (RES / "traces.json").exists():
        tr = json.loads((RES / "traces.json").read_text())
        for name, t in tr["models"].items():
            n = tr["n_tasks"]
            own = [x for x in t["items"] if "own_answer_bits" in x]
            d = [x["no_trace_bits"] - x["own_answer_bits"] for x in own]
            md = sum(d) / len(d) if d else float("nan")
            sd = math.sqrt(sum((v - md) ** 2 for v in d) / (len(d) - 1)) if len(d) > 1 else float("nan")
            trace_summary[name] = {
                "answer_bits_no_trace_mean": t["no_trace_bits"] / n,
                "ref_trace_plus_answer_bits_mean": (t["ref_trace_bits"] + t["ref_answer_bits"]) / n,
                "ref_answer_bits_given_trace_mean": t["ref_answer_bits"] / n,
                "ref_text_bits_per_byte": t["ref_bits_per_byte"],
                "own_trace_items": len(own),
                "own_answer_bits_mean": sum(x["own_answer_bits"] for x in own) / len(own) if own else None,
                "own_items_no_trace_bits_mean": sum(x["no_trace_bits"] for x in own) / len(own) if own else None,
                "paired_saving_no_trace_minus_own_mean": md, "paired_saving_se": sd / math.sqrt(len(d)) if d else None,
                "own_trace_tokens_mean": t["own_trace_tokens"] / len(own) if own else None}
            print(name, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in trace_summary[name].items()})
    (RES / "summary.json").write_text(json.dumps({"loss_pairs": summ, "task_pairs": task_pairs,
                                                  "trace_code_lengths": trace_summary,
                                                  "manifest": loss["manifest"]}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["loss", "tasks", "traces", "sizes", "roundtrip", "table", "all"])
    ap.add_argument("--models", nargs="+", default=list(MODELS))
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--batch", type=int, default=25)
    ap.add_argument("--max-chunks", type=int, default=0)
    ap.add_argument("--n", type=int, default=N_TASKS)
    ap.add_argument("--tasks-out", default="tasks.json")
    args = ap.parse_args()
    RES.mkdir(exist_ok=True)
    cmds = ["loss", "sizes", "tasks", "traces", "roundtrip", "table"] if args.cmd == "all" else [args.cmd]
    for c in cmds:
        globals()["cmd_" + c](args)


if __name__ == "__main__":
    main()
