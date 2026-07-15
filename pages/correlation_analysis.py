import streamlit as st

from utils.data_loader import load_data
from utils.plots import correlation_heatmap

df, lug_tt, lug_tl, rib_tt, rib_tl = load_data()

st.title("🔥 Correlation Analysis")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Lug TT",
        "Lug TL",
        "Rib TT",
        "Rib TL"
    ]
)

with tab1:
    st.pyplot(correlation_heatmap(lug_tt, "Lug TT"))

with tab2:
    st.pyplot(correlation_heatmap(lug_tl, "Lug TL"))

with tab3:
    st.pyplot(correlation_heatmap(rib_tt, "Rib TT"))

with tab4:
    st.pyplot(correlation_heatmap(rib_tl, "Rib TL"))