
import pandas as pd
from pathlib import Path

def load_metrics(path=None):
    if path is None:
        path = Path(__file__).resolve().parents[1] / "data" / "metrics.csv"
    return pd.read_csv(path, parse_dates=["date"])

def save_metrics(df, path=None):
    if path is None:
        path = Path(__file__).resolve().parents[1] / "data" / "metrics.csv"
    df.to_csv(path, index=False)
