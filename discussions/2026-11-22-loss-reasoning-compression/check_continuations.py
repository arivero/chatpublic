"""Rescore the archived GSM8K outputs without loading weights or generating text."""

import argparse
import json
from collections import Counter
from pathlib import Path
from statistics import mean

import score


BASE = "qwen2.5-0.5b-base"
MARKER = "The answer is"


def main(tokenizer_path):
    tasks = json.loads((score.RES / "tasks.json").read_text())["rows"]
    traces = json.loads((score.RES / "traces.json").read_text())["models"][BASE]["items"]
    for model in score.MODELS:
        short, long = [tasks[f"{model}|cot{budget}"]["records"] for budget in (128, 512)]
        changes = Counter()
        for i, (a, b) in enumerate(zip(short, long, strict=True)):
            assert i == a["i"] == b["i"] and a["gold"] == b["gold"]
            assert b["text"].startswith(a["text"])
            changes[a["ok"], b["ok"]] += 1
        print(f"{model}, {len(short)} prefixes, 128 to 512: "
              f"{changes[False, True]} gains, {changes[True, False]} losses")

    direct, short, long = [tasks[f"{BASE}|{b}"]["records"] for b in ("direct", "cot128", "cot512")]
    for rows in (short, long):
        marked = [r for r in rows if MARKER in r["text"]]
        print(f"marker in {len(marked)}, {sum(r['ok'] for r in marked)} scored correct")
    assert all(MARKER not in a["text"] and MARKER in b["text"]
               for a, b in zip(short, long) if a["ok"] != b["ok"])

    for i, (a, b, t) in enumerate(zip(direct, long, traces, strict=True)):
        assert a["i"] == b["i"] == t["i"] == i and a["gold"] == b["gold"]
        assert (MARKER in b["text"]) == ("own_answer_bits" in t)
    marked = [t for t in traces if "own_answer_bits" in t]
    for label, group in [("all", marked), ("correct", [t for t in marked if long[t["i"]]["ok"]]),
                         ("wrong", [t for t in marked if not long[t["i"]]["ok"]])]:
        print(f"{label} (n={len(group)}), direct correct {sum(direct[t['i']]['ok'] for t in group)}, "
              f"gold bits {mean(t['no_trace_bits'] for t in group):.2f} to "
              f"{mean(t['own_answer_bits'] for t in group):.2f}")

    # Identify the most frequent complete final line, including its leading newline.
    texts = [r["text"] for r in long]
    line, count = Counter(s.rsplit("\n", 1)[1] for s in texts if "\n" in s).most_common(1)[0]
    suffix = "\n" + line
    cleaned = [s.removesuffix(suffix) for s in texts]
    assert all(score.extract(s) == r["pred"] for s, r in zip(cleaned, long))
    correct = sum(score.same_number(score.extract(s), r["gold"]) for s, r in zip(cleaned, long))
    print(f"{count} copies of {suffix!r}")
    print(f"removed {len(suffix)*count} of {sum(map(len, texts))} characters, "
          f"all predictions unchanged, {correct} correct")

    if tokenizer_path:
        from tokenizers import Tokenizer
        tokenizer = Tokenizer.from_file(str(tokenizer_path))

        def tokens(strings):
            return sum(len(e.ids) for e in tokenizer.encode_batch(strings, add_special_tokens=False))

        before, after = tokens(texts), tokens(cleaned)
        print(f"visible tokens {before} to {after}, difference {before-after}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokenizer", type=Path, help="Local tokenizer.json for the pinned Qwen base")
    main(parser.parse_args().tokenizer)
