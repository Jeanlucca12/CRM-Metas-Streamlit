
import streamlit as st
from app.utils import calc_percent

def metric_card(title, real, meta, currency=False):
    pct = calc_percent(real, meta)
    st.markdown(f"#### {title}")
    c1, c2 = st.columns(2)
    if currency:
        c1.metric("Atual", f"R$ {real:,.2f}")
        c2.metric("Meta", f"R$ {meta:,.2f}")
    else:
        c1.metric("Atual", int(real))
        c2.metric("Meta", int(meta))
    st.progress(min(max(pct/100, 0), 1))
    st.caption(f"{pct}%")
