import logging
import pandas as pd
from typing import Dict, Any

logger = logging.getLogger(__name__)


def compute_ema(series: pd.Series, period: int) -> pd.Series:
    return series.ewm(span=period, adjust=False).mean()


def compute_rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.clip(lower=0).rolling(period).mean()
    loss = (-delta.clip(upper=0)).rolling(period).mean()
    rs = gain / loss.replace(0, 1e-9)
    return 100 - (100 / (1 + rs))


def generate_signal(df: pd.DataFrame, ema_fast: int = 9, ema_slow: int = 21, rsi_period: int = 14) -> Dict[str, Any]:
    df = df.copy()
    df["ema_fast"] = compute_ema(df["close"], ema_fast)
    df["ema_slow"] = compute_ema(df["close"], ema_slow)
    df["rsi"] = compute_rsi(df["close"], rsi_period)

    last = df.iloc[-1]
    prev = df.iloc[-2]

    ema_cross_up = prev["ema_fast"] <= prev["ema_slow"] and last["ema_fast"] > last["ema_slow"]
    ema_cross_down = prev["ema_fast"] >= prev["ema_slow"] and last["ema_fast"] < last["ema_slow"]

    if ema_cross_up and last["rsi"] < 65:
        signal = "BUY"
    elif ema_cross_down and last["rsi"] > 35:
        signal = "SELL"
    else:
        signal = "HOLD"

    return {
        "signal": signal,
        "close": round(last["close"], 2),
        "ema_fast": round(last["ema_fast"], 2),
        "ema_slow": round(last["ema_slow"], 2),
        "rsi": round(last["rsi"], 2),
        "timestamp": str(last["timestamp"]),
    }
