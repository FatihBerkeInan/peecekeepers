# PEEcekeepers

### Discreet wearable urine management, designed around movement and dignity.

A wearable collection system integrating a compartmentalized reservoir, an athletic-garment support structure, and experimental graphene leak sensing. The work brings together mechanical design, prototyping, quantitative motion analysis, and electrode characterization.

![PEEcekeepers wearable assembly rendering](assets/wearable-render.jpg)

**33.4% lower mean bag displacement** in five paired running trials · **25 LIG fabrication conditions** characterized · **CAD-to-prototype engineering**

[Design](#design) · [Results](#results) · [Reproduce the analysis](#reproduce-the-analysis) · [Team](#team)

## Design

The collection architecture uses a flexible PVC reservoir, internal compartmentalization, inlet and drainage valves, and a supporting garment pocket. The design addresses both fluid containment and the movement of a filled collection bag against the body.

![Assembly drawing with parts list](assets/assembly-drawing.jpg)

[View the assembly drawing (PDF)](docs/wearable-assembly-drawing.pdf)

## Results

### Mechanical stability during running

At individually selected running speeds of 5.0–8.0 mph, the prototype showed lower mean displacement in all five paired trials. Mean displacement was **11.67 mm**, compared with **17.52 mm** for the predicate, a **33.4% descriptive reduction**.

![Paired running displacement and fluid dispersion measurements](assets/motion-results.png)

The second panel evaluates internal fluid motion using vertical image dispersion. Mean values were **105.2 pixels** for the prototype and **114.6 pixels** for the predicate; this comparison did not establish a statistically significant difference (paired two-sided test, p ≈ 0.534). Each line connects a matched trial, and diamonds show the means.

### Graphene leak-sensor characterization

A 5 × 5 laser power–speed matrix was fabricated on polyimide and measured for electrical resistance, connecting manufacturing choices to electrode performance.

<table><tr><td width="42%"><img src="assets/lig-fabrication-matrix.jpg" alt="Actual 25-electrode fabrication matrix"></td><td width="58%"><img src="assets/lig-resistance.png" alt="Measured resistance for each laser setting"></td></tr></table>

Resistance ranged from **116 to 890 Ω**. An additive two-factor analysis identifies a stronger speed effect (p ≈ 0.000259) than power effect (p ≈ 0.924). With one measurement per condition, interaction and measurement variation cannot be separated. This is electrode fabrication characterization, rather than a validated urine-detection accuracy result.

## Reproduce the analysis

```powershell
git clone https://github.com/FatihBerkeInan/peecekeepers.git
cd peecekeepers
python -m pip install -r requirements.txt
python analysis/reproduce.py
```

The script rebuilds both figures and a numerical summary from the included CSV files.

| Resource | Contents |
| --- | --- |
| [Running motion](data/running_motion.csv) | Five paired displacement measurements and treadmill speeds |
| [Fluid dispersion](data/fluid_dispersion.csv) | Five paired image-analysis measurements |
| [Electrode resistance](data/lig_resistance.csv) | All 25 power–speed conditions |
| [Methods and provenance](docs/methods.md) | Test conditions, source mapping, and analysis details |
| [Analysis](analysis/reproduce.py) | Reproducible figures and summary statistics |

## Team

Fatih B. Inan · Dhrusti Parmar · Emaan Jalal · Jack Wong · Siffah Bonsu

[Research profile](https://scholar.google.com/citations?user=NAZg13cAAAAJ) · [finan3@gatech.edu](mailto:finan3@gatech.edu)
