#!/bin/sh
# Run in the directory containing lakefile.toml. Axiom lists can wrap.
set -eu
lake build AngularResidues
report=$(mktemp)
trap 'rm -f "$report"' EXIT
lake env lean Audit.lean > "$report" || { cat "$report"; exit 1; }
cat "$report"
python3 - "$report" <<'PY'
from pathlib import Path
import re
import sys

names = re.findall(r"^#print axioms (\S+)", Path("Audit.lean").read_text(), re.M)
reports = re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]*)\]",
                     Path(sys.argv[1]).read_text())
if not names or [name for name, _ in reports] != names:
    raise SystemExit("Missing or unexpected axiom report")
for name, axioms in reports:
    bad = set(axioms.replace(",", " ").split()) - {"propext", "Classical.choice", "Quot.sound"}
    if bad:
        raise SystemExit(f"{name} depends on {sorted(bad)}")
print(f"Verified the dependencies of {len(names)} declarations.")
PY

if [ "${1:-}" = "--external" ]; then
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"; rm -f "$report"' EXIT
    # Export only the audited conclusions and the declarations they depend on.
    lake env leanexport AngularResidues -- $(awk '/^#print axioms / {print $3}' Audit.lean) > "$tmp/core.ndjson"
    python3 - "$tmp" <<'PY'
import json
from pathlib import Path
import re
import sys

tmp = Path(sys.argv[1])
source = tmp / "core.ndjson"
wanted = set(re.findall(r"^#print axioms (\S+)", Path("Audit.lean").read_text(), re.M))
names = {0: ""}
found = set()
with source.open() as stream:
    for line in stream:
        if not line.startswith(('{"in":', '{"thm":')):
            continue
        row = json.loads(line)
        if "str" in row:
            part = row["str"]
            parent = names.get(part["pre"])
            if parent in ("", "Angular"):
                names[row["in"]] = (parent + "." if parent else "") + part["str"]
        if "thm" in row:
            found.add(names.get(row["thm"]["name"]))
if wanted - found:
    raise SystemExit(f"Missing theorem(s) in export: {wanted - found}")
print(f"Export includes all {len(wanted)} requested theorems.")
config = {
    "export_file_path": str(source.resolve()),
    "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"],
    "unpermitted_axiom_hard_error": True,
    "nat_extension": True, "string_extension": True,
    "pp_declars": ["Angular.exact_test", "Angular.sharp_design", "Angular.reconstruction"],
    "pp_to_stdout": True, "print_success_message": True,
}
(tmp / "nanoda.json").write_text(json.dumps(config))
PY
    lake env leanchecker --from-export "$tmp/core.ndjson"
    lake env nanoda_bin "$tmp/nanoda.json"
    lake env lean4lean --import "$tmp/core.ndjson"
fi
