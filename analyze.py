"""Tensile-test analysis. Usage: python scripts/analyze.py [path/to/data.csv]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
D0_MM, L0_MM = 12.50, 50.00          # specimen: replace with measured values
ELASTIC_POINTS = 5                   # rows (from zero) used for the modulus fit
OFFSET = 0.002                       # 0.2 % offset

path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "tensile_data.csv"
ext, force = np.loadtxt(path, delimiter=",", skiprows=1, usecols=(0, 1), unpack=True)

area = np.pi * D0_MM**2 / 4
strain = ext / L0_MM
stress = force * 1000 / area

E, b = np.polyfit(strain[:ELASTIC_POINTS], stress[:ELASTIC_POINTS], 1)

# 0.2 % offset yield: first crossing of the curve and the offset line
diff = stress - (E * (strain - OFFSET) + b)
i = np.argmax(diff < 0)
t = diff[i - 1] / (diff[i - 1] - diff[i])
ey = strain[i - 1] + t * (strain[i] - strain[i - 1])
sy = stress[i - 1] + t * (stress[i] - stress[i - 1])

k = np.argmax(stress)
uts, eu = stress[k], strain[k]
toughness = np.sum((stress[1:] + stress[:-1]) / 2 * np.diff(strain))   # MJ/m^3

# True stress-strain (valid only up to maximum force)
true_strain = np.log1p(strain[: k + 1])
true_stress = stress[: k + 1] * (1 + strain[: k + 1])
plastic = true_strain - true_stress / E
mask = (strain[: k + 1] >= 0.01) & (plastic > 0)
n, lnK = np.polyfit(np.log(plastic[mask]), np.log(true_stress[mask]), 1)

results = [
    ("Initial area A0", f"{area:.2f}", "mm^2"),
    ("Young's modulus E (fit)", f"{E/1000:.1f}", "GPa"),
    ("Proportional limit (last fitted point)", f"{stress[ELASTIC_POINTS-1]:.1f}", "MPa"),
    ("Yield strength, 0.2 % offset", f"{sy:.1f}", "MPa"),
    ("Maximum force", f"{force[k]:.1f}", "kN"),
    ("Ultimate tensile strength", f"{uts:.1f}", "MPa"),
    ("Strain at maximum force", f"{eu*100:.1f}", "%"),
    ("True stress at maximum force", f"{true_stress[-1]:.1f}", "MPa"),
    ("Modulus of resilience (sy^2/2E)", f"{sy**2/(2*E):.3f}", "MJ/m^3"),
    ("Energy density up to last point", f"{toughness:.1f}", "MJ/m^3"),
    ("Hollomon exponent n", f"{n:.3f}", "-"),
    ("Hollomon coefficient K", f"{np.exp(lnK):.0f}", "MPa"),
]
(ROOT / "results").mkdir(exist_ok=True)
(ROOT / "figures").mkdir(exist_ok=True)
(ROOT / "results" / "results.csv").write_text(
    "property,value,unit\n" + "".join(f'"{a}",{v},{u}\n' for a, v, u in results))
for r in results:
    print(*r, sep=" | ")

NOTE = "Example dataset"

def save(fig, name):
    fig.text(0.99, 0.01, NOTE, ha="right", fontsize=8, color="gray")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(ROOT / "figures" / name, dpi=200)
    plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(strain, stress, "o-", ms=4, label="Engineering")
ax.plot(np.r_[0, np.log1p(strain[1:k+1])], np.r_[0, true_stress[1:]], "--", label="True (to max force)")
ax.plot(ey, sy, "s", ms=8, label=f"0.2 % yield: {sy:.0f} MPa")
ax.plot(eu, uts, "^", ms=9, label=f"UTS: {uts:.0f} MPa")
ax.set(xlabel="Strain (mm/mm)", ylabel="Stress (MPa)", title="Stress-strain curve", ylim=(0, 470))
ax.grid(alpha=0.3); ax.legend(loc="lower right")
save(fig, "stress_strain.png")

fig, ax = plt.subplots(figsize=(8, 5))
m = strain <= 0.01
ax.plot(strain[m], stress[m], "o-", label="Data")
x = np.array([OFFSET, ey + 0.0005])
ax.plot(x, E * (x - OFFSET) + b, "--", label="0.2 % offset line")
ax.plot(ey, sy, "s", ms=8, label=f"Yield: {sy:.1f} MPa")
ax.set(xlabel="Strain (mm/mm)", ylabel="Stress (MPa)", title="Elastic region and yield", xlim=(0, 0.01), ylim=(0, 300))
ax.grid(alpha=0.3); ax.legend(loc="lower right")
save(fig, "elastic_region.png")

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(ext, force, "o-", ms=4)
ax.set(xlabel="Extension (mm)", ylabel="Force (kN)", title="Force-extension curve")
ax.grid(alpha=0.3)
save(fig, "force_extension.png")
