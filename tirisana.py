from pathlib import Path

import pandas as pd

BASE = Path(__file__).parent
RAW_FILE = BASE / "dati" / "ai4i2020.csv"  
CLEAN_FILE = BASE / "tirs.csv"              

df = pd.read_csv(RAW_FILE, encoding="utf-8-sig")
print("Rows before cleaning:", len(df))

print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))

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

failure_modes = ["twf", "hdf", "pwf", "osf", "rnf"]
has_a_mode = df[failure_modes].sum(axis=1) > 0
contradictory = (df["machine_failure"] == 1) != has_a_mode
print("Rows with contradictory failure labels:", int(contradictory.sum()))

df = df[~contradictory].reset_index(drop=True)

df.to_csv(CLEAN_FILE, index=False)

print("Rows after cleaning:", len(df))
print("Cleaned dataset saved as", CLEAN_FILE.name)
