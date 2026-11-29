"""tirisana.py - cleans the raw AI4I 2020 dataset and saves the result as tirs.csv.

Run this script first, then modelis.py. The original file in dati/ is only read, never changed.
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).parent
RAW_FILE = BASE / "dati" / "ai4i2020.csv"   # original download, stays untouched
CLEAN_FILE = BASE / "tirs.csv"              # cleaned output

# The raw file starts with a hidden BOM marker, so it is read explicitly as utf-8-sig to make sure no tool keeps that marker inside the first column name.
df = pd.read_csv(RAW_FILE, encoding="utf-8-sig")
print("Rows before cleaning:", len(df))

# Missing values and duplicate rows are counted first, because either would distort the model and this report documents that this file has none.
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))

# Column names are renamed because the originals contain spaces and brackets (for example "Air temperature [K]") that are awkward and error-prone to type in code.
df = df.rename(columns={
    "UDI": "udi",
    "Product ID": "product_id",
    "Type": "type",
    "Air temperature [K]": "air_temp_k",
    "Process temperature [K]": "process_temp_k",
    "Rotational speed [rpm]": "rot_speed_rpm",
    "Torque [Nm]": "torque_nm",
    "Tool wear [min]": "tool_wear_min",
    "Machine failure": "machine_failure",
    "TWF": "twf",
    "HDF": "hdf",
    "PWF": "pwf",
    "OSF": "osf",
    "RNF": "rnf",
})

# Rows are found where the overall failure label disagrees with the five failure-mode columns, because a machine cannot both have failed and have no failure cause (or the reverse).
failure_modes = ["twf", "hdf", "pwf", "osf", "rnf"]
has_a_mode = df[failure_modes].sum(axis=1) > 0
contradictory = (df["machine_failure"] == 1) != has_a_mode
print("Rows with contradictory failure labels:", int(contradictory.sum()))

# Those rows are removed rather than corrected, because there is no way to know which of the two conflicting labels is the true one.
df = df[~contradictory].reset_index(drop=True)

# The cleaned data is saved to a new file without the row index, so the original CSV in dati/ is never overwritten.
df.to_csv(CLEAN_FILE, index=False)

print("Rows after cleaning:", len(df))
print("Cleaned dataset saved as", CLEAN_FILE.name)
