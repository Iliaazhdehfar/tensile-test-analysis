# Tensile Test of a Metallic Specimen (ASTM E8/E8M Framework)

_This project demonstrates tensile-test analysis using an example dataset._

**Author:** _[ Ilia Azhdehfar ]_ · **Course / Lab:** _[ Mechanics of Materials Laboratory ]_ · **Date:** _[ oct 2023 ]_

## Abstract

This report demonstrates the analysis of a uniaxial tensile test on a round 12.50 mm specimen, assumed to be low-carbon steel. For the example dataset, Young's modulus is 199.8 GPa, the 0.2 % offset yield strength is 248.8 MPa and the ultimate tensile strength is 391.1 MPa, reached at 10 % engineering strain.

## 1. Objectives

- Obtain force-extension and stress-strain curves.
- Determine elastic modulus, yield strength, tensile strength and strain-hardening behaviour.
- Present a reproducible analysis workflow.

## 2. Theory

| Quantity | Relation |
|---|---|
| Initial area | A₀ = π d₀² / 4 |
| Engineering stress | σ = F / A₀ |
| Engineering strain | ε = ΔL / L₀ |
| Young's modulus | E = Δσ / Δε (linear region) |
| True stress (up to max. force) | σₜ = σ (1 + ε) |
| True strain (up to max. force) | εₜ = ln(1 + ε) |
| Hollomon hardening | σₜ = K εₚⁿ |
| Modulus of resilience | Uᵣ = σᵧ² / 2E |

## 3. Experimental design

| Item | Value |
|---|---|
| Material | Low-carbon steel (assumed) |
| Specimen | Round, d₀ = 12.50 mm |
| Gauge length | L₀ = 50.00 mm (4D) |
| Initial area | A₀ = 122.72 mm² |
| Temperature | 23 °C (assumed) |

The full method is in [docs/PROCEDURE.md](docs/PROCEDURE.md).

## 4. Results

![Stress-strain curve](figures/stress_strain.png)

| Property | Value |
|---|---|
| Young's modulus, E | 199.8 GPa |
| Proportional limit (approx.) | 243.6 MPa |
| Yield strength, 0.2 % offset | 248.8 MPa |
| Maximum force | 48.0 kN |
| Ultimate tensile strength | 391.1 MPa |
| Strain at maximum force | 10.0 % |
| True stress at maximum force | 430.3 MPa |
| Modulus of resilience | 0.155 MJ/m³ |
| Energy density up to last data point | 55.7 MJ/m³ |
| Hollomon n / K (1-10 % strain) | 0.203 / 693 MPa |

![Elastic region](figures/elastic_region.png)

![Force-extension curve](figures/force_extension.png)

### Sample calculation

- A₀ = π × 12.50² / 4 = 122.72 mm²
- UTS = 48 000 N / 122.72 mm² = 391.1 MPa

## 5. Discussion

- **Elastic region:** the response is linear up to about 244 MPa (ε ≈ 0.0012). The fitted modulus is close to the typical value of about 200 GPa for steel. Since this is an example dataset, the agreement is not a validation.
- **Yielding:** the 0.2 % offset method gives 248.8 MPa. The 243.6 MPa point marks the end of the linear region and is not the offset yield strength.
- **Strain hardening and necking:** stress rises to a maximum at 10 % strain and then falls. On a real specimen this drop corresponds to necking. True stress is therefore reported only up to maximum force.
- **Hardening fit:** the fitted n (0.203) does not match the true strain at maximum force (about 0.095), although the Considère criterion predicts they should be similar for a material that follows Hollomon's law. A single power law does not describe this dataset well, so n and K are indicative only.

## 6. Sources of error and limitations

- Strain is computed from extension divided by L₀. If extension is crosshead displacement, machine compliance and grip slip make the modulus unreliable; use an extensometer.
- The elastic fit uses only five points.
- Final gauge length and neck diameter are unavailable, so elongation after fracture and reduction of area are **not reported**.
- The last data point (317.8 MPa at 16 %) is not confirmed as fracture.

## 7. Conclusion

The workflow yields E ≈ 200 GPa, σᵧ ≈ 249 MPa and UTS ≈ 391 MPa for the example dataset. Real conclusions about a material require measured dimensions and machine-exported data.

## Reproduce

```bash
pip install -r requirements.txt
python scripts/analyze.py                 # or: python scripts/analyze.py your_data.csv
```

For your own data, keep the column order (extension in mm, force in kN) and update `D0_MM`, `L0_MM` and `ELASTIC_POINTS` in the script. Then update the values and text in this README.

## Repository structure

```
data/      tensile_data.csv
scripts/   analyze.py
figures/   generated plots
results/   results.csv
docs/      PROCEDURE.md
```

## Reference

ASTM E8/E8M-25, *Standard Test Methods for Tension Testing of Metallic Materials*, ASTM International. The procedure here is a teaching summary; consult the standard for requirements.
