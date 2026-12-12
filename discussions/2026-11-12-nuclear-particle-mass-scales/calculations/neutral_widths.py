"""Reproduce the two neutral-pion hypotheses using the same final state."""
from csv import DictReader
from math import hypot
from pathlib import Path

with (Path(__file__).resolve().parents[1] / "data/neutral-widths.tsv").open() as source:
    data = {r["quantity"]: (float(r["value"]), float(r["sigma"]))
            for r in DictReader(source, delimiter="\t")}

z, dz = data["Z_mass"]
w, dw = data["Z_total"]
m, dm = data["pi0_mass"]
total, dt = data["pi0_total"]
b, db = data["gamma_gamma_fraction"]
measured, stat = data["PrimEx_gamma_gamma_stat"]
error = hypot(stat, data["PrimEx_gamma_gamma_syst"][1])
scaled = 1e9*w*(m/z)**3
ds = scaled*hypot(dw/w, 3*dm/m, 3*dz/z)
print("PDG 2026 BW convention, independent errors, all widths in eV")
print(f"Cubic rescaling {scaled:.6f} +/- {ds:.6f}")
print(f"Ratio to listed total {scaled/total:.6f}, difference {(scaled-total)/hypot(ds,dt):.2f} sigma")
print(f"PrimEx combined {measured:.3f} +/- {error:.6f}")
for target, factor, df in (("total", b, db), ("two-photon", 1, 0)):
    prediction = factor*scaled
    sigma = hypot(factor*ds, scaled*df)
    print(f"Match {target}: two-photon width {prediction:.6f} +/- {sigma:.6f}, "
          f"difference {(prediction-measured)/hypot(sigma,error):.2f} sigma")
print(f"Two-photon predictions differ by {(1-b)*scaled:.6f} eV")
