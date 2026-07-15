import pandas as pd

def load_data():
    from pathlib import Path

    print(Path.cwd())
    print(list(Path("data").glob("*")))
    df = pd.read_csv("data/TC COMPILED DATA.csv")

    # Cleaning
    df = df.iloc[1:].reset_index(drop=True)
    df.columns = df.iloc[0]
    df = df.iloc[1:].reset_index(drop=True)

    # Convert numeric columns
    numeric_cols = [
        "Cure time",
        "Platen",
        "Jacket",
        "3rd belt Edge- Cure equivalent",
        "Shoulder Gauge"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col])

    # Split datasets
    lug_tt = df[(df["Pattern"] == "Lug") & (df["Type"] == "TT")]
    lug_tl = df[(df["Pattern"] == "Lug") & (df["Type"] == "TL")]
    rib_tt = df[(df["Pattern"] == "Rib") & (df["Type"] == "TT")]
    rib_tl = df[(df["Pattern"] == "Rib") & (df["Type"] == "TL")]

    return df, lug_tt, lug_tl, rib_tt, rib_tl