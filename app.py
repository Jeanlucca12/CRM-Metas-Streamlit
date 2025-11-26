
import streamlit as st
import pandas as pd
from app.loaders import load_metrics, save_metrics
from app.dashboard import metric_card

st.set_page_config(page_title="CRM Metas", layout="wide")
st.title("CRM de Metas – Dashboard com Upload")
st.caption("Jean – SDR")

df = load_metrics()

st.subheader("Upload de CSV para atualizar métricas")
file = st.file_uploader("Envie um CSV correspondente ao modelo", type=["csv"])

if file:
    try:
        new_df = pd.read_csv(file, parse_dates=["date"])
        df = new_df
        save_metrics(df)
        st.success("Métricas atualizadas com sucesso!")
    except Exception as e:
        st.error(f"Erro ao processar arquivo: {e}")

st.write("---")

latest = df.sort_values("date").iloc[-1]

col1, col2, col3 = st.columns(3)
with col1:
    metric_card("Entrevistas", latest.entrevistas_real, latest.entrevistas_meta)
with col2:
    metric_card("Subidos", latest.subidos_real, latest.subidos_meta)
with col3:
    metric_card("Pagos", latest.pagos_real, latest.pagos_meta)

st.write("---")

c4, c5 = st.columns(2)
with c4:
    metric_card("Faturamento (R$)", latest.faturamento_real, latest.faturamento_meta, currency=True)
with c5:
    metric_card("Crédito Concedido (R$)", latest.credito_real, latest.credito_meta, currency=True)
