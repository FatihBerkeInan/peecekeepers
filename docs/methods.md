# Methods and data provenance

## Mechanical testing

The running-motion table was transcribed from the archived final design report, “Running speeds and bag displacements for each participant.” Trial labels retain row correspondence without publishing identities or interview records. A 300 mL water load was evaluated during 30-second treadmill recordings, excluding the first 10 seconds. Running speed was selected for each participant.

Fluid-dispersion testing used 300 mL dyed water and 15 mL oil at 3 mph. Image analysis quantified the vertical dispersion of the oil region. The five reported paired measurements are in fluid_dispersion.csv. Pixel measurements are a test-specific image metric, not calibrated physical displacement.

## Electrode characterization

lig_resistance.csv is a direct conversion of LIG_ResistanceData.xlsx. Rows encode laser power (30–38%); columns encode laser speed (50–58%); resistance is in ohms. The system was a PLS6.150D 60 W CO2 laser. Percent settings describe that machine and are not portable absolute laser parameters.

## Statistical handling

The public figures reproduce the source tables. Running displacement reduction is descriptive and is calculated from unrounded row means. The original report lists a one-sided p-value of 0.0546, which does not match a paired t-test of its printed table. The script therefore reports its recomputed value in summary.json, while the portfolio headline uses only the directly observable means. Fluid dispersion uses a paired, two-sided t-test. The LIG calculation is two-way ANOVA without replication: an additive model with 4 power, 4 speed, and 16 residual degrees of freedom. It does not separately estimate interaction.

## Visual and code provenance

Assembly and electrode images are original project materials preserved in the engineering portfolio. The drawing PDF is the archived assembly drawing. The Python analysis was prepared for this reproducible public presentation; it is not represented as the original acquisition software. This leak-sensing electrode study is separate from the Texas A&M high-throughput electrochemical electrode research.
