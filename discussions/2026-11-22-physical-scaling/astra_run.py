#!/usr/bin/env python3
"""Generate the fluid-test answers with the two Astra models through the codex CLI.

    python astra_run.py generate PROMPTS.jsonl OUTDIR

Each answer is one fresh `codex exec` session in an empty working directory:
read-only sandbox, web search disabled, reasoning effort medium, no repository
text. Three sessions per prompt per model. The order of the 48 sessions is
shuffled so that the two models are interleaved in time. Blind ids come from
the system random source and nothing that pairs them with a model is printed.

Python 3 standard library; codex CLI 0.172.0.
"""
import json
import random
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MODELS = {"A1": "gpt-6-astra", "A2": "gpt-6.2-astra"}
RUNS = [1, 2, 3]
EFFORT = "medium"
WORKERS = 3
TIMEOUT = 900


def one(job):
    code, p, run, outdir = job
    raw = outdir / "raw"
    stem = f"{code}_{p['id']}_{run}"
    with tempfile.TemporaryDirectory(prefix="fluid_empty_") as empty:
        cmd = ["codex", "exec", "-m", MODELS[code], "-s", "read-only", "--skip-git-repo-check",
               "-c", f'model_reasoning_effort="{EFFORT}"', "-c", 'web_search="disabled"',
               "-o", str(raw / f"{stem}.out.txt"), "-"]
        t0 = time.time()
        try:
            r = subprocess.run(cmd, input=p["prompt"], capture_output=True, text=True, cwd=empty, timeout=TIMEOUT)
            log, rc = r.stdout + r.stderr, r.returncode
        except subprocess.TimeoutExpired as e:
            log, rc = (e.stdout or "") + (e.stderr or "") if isinstance(e.stdout, str) else "", -9
        secs = round(time.time() - t0, 1)
    (raw / f"{stem}.log.txt").write_text(log)
    out = raw / f"{stem}.out.txt"
    answer = out.read_text() if out.exists() else ""
    m = re.search(r"tokens used\s*\n\s*([\d,\.]+)", log)
    tokens = int(re.sub(r"[^\d]", "", m.group(1))) if m else None
    return {"model": code, "prompt_id": p["id"], "item": p["item"], "version": p["version"], "seed": run,
            "exit_code": rc, "seconds": secs, "tokens_used_total": tokens,
            "web_searches": len(re.findall(r"^web search", log, flags=re.M)),
            "shell_commands": len(re.findall(r"^exec\b", log, flags=re.M)),
            "answer_chars": len(answer), "answer": answer}


def generate(prompts_path, outdir):
    outdir = Path(outdir)
    (outdir / "raw").mkdir(parents=True, exist_ok=True)
    prompts = [json.loads(l) for l in Path(prompts_path).read_text().splitlines()]
    jobs = [(code, p, run, outdir) for code in MODELS for p in prompts for run in RUNS]
    random.SystemRandom().shuffle(jobs)
    with ThreadPoolExecutor(WORKERS) as ex:
        rows = list(ex.map(one, jobs))
    ids = random.SystemRandom().sample(range(10000, 100000), len(rows))
    for r, i in zip(rows, ids):
        r["blind_id"] = f"C{i}"
    rows.sort(key=lambda r: r["blind_id"])
    with open(outdir / "responses_astra.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    bad = sum(1 for r in rows if r["exit_code"] != 0 or not r["answer"].strip())
    print(len(rows), "answers written;", bad, "failed or empty")


if __name__ == "__main__":
    {"generate": generate}[sys.argv[1]](*sys.argv[2:])
