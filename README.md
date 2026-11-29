# Modelis no sistēmas datiem

A small machine-learning project that predicts whether an industrial machine will fail, using sensor-style measurements.

## What the project does

- **Dataset:** AI4I 2020 Predictive Maintenance Dataset (UCI Machine Learning Repository, CC BY 4.0). It is a *synthetic* dataset with 10,000 rows describing a machine process: product type (L/M/H), air temperature, process temperature, rotational speed, torque, tool wear, and whether the machine failed.
- **Cleaning (`tirisana.py`):** reads the original file from `dati/`, renames the awkward column names, removes 27 rows whose failure labels contradict each other, and saves the result as `tirs.csv` (9,973 rows). The original file is never changed.
- **Prediction goal (`modelis.py`):** trains a Random Forest classifier to predict `machine_failure` (0 = normal, 1 = failure) and compares its test accuracy with a majority-class baseline.
- **Report:** `rezultati.md` explains the data, the results, the possible errors and the limits of the model.

## How to run

1. Install the libraries:
   ```
   pip install pandas scikit-learn
   ```
2. Run the cleaning script first (it creates `tirs.csv`):
   ```
   python tirisana.py
   ```
3. Then run the model script (it reads `tirs.csv`):
   ```
   python modelis.py
   ```

## Required Python libraries

- `pandas`
- `scikit-learn`

## Files

```
dati/ai4i2020.csv   original dataset (unchanged)
dati/AVOTS.txt      source, download date, licence
tirisana.py         data cleaning
tirs.csv            cleaned dataset
modelis.py          model training and evaluation
rezultati.md        results and interpretation
```
