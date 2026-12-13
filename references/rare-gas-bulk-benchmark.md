# Rare-gas bulk benchmark

Source: J. Chem. Phys. 131, 244508 (2009), Table III, experimental rows: https://www2.ph.ed.ac.uk/~aherman2/wp-content/uploads/2021/04/JChemPhys_131_244508_2009.pdf . FCC volume per atom a³/4. Predict K=8 E_coh/v without fitting; convert cm^-1 to joules with hc*100. Reference and prediction in kbar.

|Atom|a Å|E cm^-1|K ref|K predicted|signed error %|effective nm|
|---|---:|---:|---:|---:|---:|---:|
|Ne|4.464|161.6|11|11.548|4.98|68.59|
|Ar|5.3|645.5|26.7|27.561|3.22|69.75|
|Kr|5.646|931.9|36.1|32.913|-8.83|78.97|
|Xe|6.132|1319|36.4|36.363|-0.10|72.07|

The experimental compilation includes zero-point effects; the static pair model does not. This is a small external benchmark, not matched-condition precision validation. Do not fit exponents from K then claim independent K prediction. Thermal validation remains open: https://doi.org/10.1103/PhysRevB.6.2433 reports that a Lennard-Jones model can agree with Xe elastic data while failing low-temperature heat capacity. https://doi.org/10.1103/PhysRevB.7.1571 shows sensitivity of thermal expansion to potential choice. https://doi.org/10.1016/0022-3697(67)90252-1 documents strong temperature dependence of bulk modulus. Next acquire independent phonon DOS moments and matched-volume calorimetry; low-T acoustic heat capacity requires shear information, not just K.
