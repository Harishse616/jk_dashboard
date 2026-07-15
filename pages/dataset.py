import streamlit as st
from utils.data_loader import load_data

st.title("📊 Dataset Explorer")

df, lug_tt, lug_tl, rib_tt, rib_tl = load_data()

st.subheader("Cleaned Dataset")

st.dataframe(df, use_container_width=True)

st.write(f"Rows : {len(df)}")
st.write(f"Columns : {len(df.columns)}")