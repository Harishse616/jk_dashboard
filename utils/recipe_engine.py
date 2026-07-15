import pandas as pd
import streamlit as st
from utils.data_loader import load_data

df, lug_tt, lug_tl, rib_tt, rib_tl = load_data()


def recommend_recipes(
    df,
    shoulder_gauge,
    pattern,
    tyre_type,
    tolerance=1.5
):
    """
    Finds all curing recipes that produce the desired Shoulder Gauge.

    Parameters
    ----------
    df : pandas.DataFrame
    shoulder_gauge : float
    pattern : str ('Lug' or 'Rib')
    tyre_type : str ('TT' or 'TL')
    tolerance : float

    Returns
    -------
    pandas.DataFrame
    """

    # Filter the data
    filtered = df[
        (df["Pattern"] == pattern) &
        (df["Type"] == tyre_type) &
        (df["Shoulder Gauge"] >= shoulder_gauge - tolerance) &
        (df["Shoulder Gauge"] <= shoulder_gauge + tolerance)
    ]

    if filtered.empty:
        st.warning("No matching data found.")
        return pd.DataFrame()

    # Group identical recipes
    summary = (
        filtered
        .groupby([
            "Cure time",
            "Platen",
            "Jacket",
            "3rd belt Edge- Cure equivalent"
        ])
        .agg(
            Frequency=("Shoulder Gauge", "count"),
            Mean_Shoulder_Gauge=("Shoulder Gauge", "mean"),
            Std_Shoulder_Gauge=("Shoulder Gauge", "std"),
            Min_Shoulder_Gauge=("Shoulder Gauge", "min"),
            Max_Shoulder_Gauge=("Shoulder Gauge", "max")
        )
        .reset_index()
    )

    # Replace NaN std (only one sample)
    summary["Std_Shoulder_Gauge"] = summary["Std_Shoulder_Gauge"].fillna(0)

    # Confidence
    total = summary["Frequency"].sum()
    summary["Confidence (%)"] = (
        summary["Frequency"] / total * 100
    ).round(2)

    # Sort
    summary = summary.sort_values(
        by=["Frequency", "Std_Shoulder_Gauge"],
        ascending=[False, True]
    ).reset_index(drop=True)

    return summary

