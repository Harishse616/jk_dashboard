from utils.data_loader import load_data
from utils.recipe_engine import recommend_recipes
import streamlit as st

df, lug_tt, lug_tl, rib_tt, rib_tl = load_data()

pattern = st.selectbox(
    "Pattern",
    ["Lug","Rib"]
)

tyre_type = st.selectbox(
    "Type",
    ["TT","TL"]
)

sg = st.number_input(
    "Target Shoulder Gauge",
    value=42.0
)

tol = st.slider(
    "Tolerance",
    0.0,
    5.0,
    1.5
)

if st.button("Find Recipes"):

    recipes = recommend_recipes(
        df,
        sg,
        pattern,
        tyre_type,
        tol
    )

    st.dataframe(recipes)