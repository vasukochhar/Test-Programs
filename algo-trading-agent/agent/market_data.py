import pandas as pd
import logging
from pathlib import Path
from typing import List, Dict

logger = logging.getLogger(__name__)


def load_ohlcv_from_csv(path: str = "data/btc_usdt_ohlcv.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [c.lower() for c in df.columns]
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp").reset_index(drop=True)
    return df


def generate_mock_ohlcv(n: int = 200) -> pd.DataFrame:
    """Generate synthetic BTC/USDT OHLCV data for testing."""
    import numpy as np
    np.random.seed(42)
    dates = pd.date_range("2025-01-01", periods=n, freq="h")
    close = 40000 + np.cumsum(np.random.randn(n) * 200)
    close = np.maximum(close, 20000)
    df = pd.DataFrame({
        "timestamp": dates,
        "open": close * (1 - np.abs(np.random.randn(n) * 0.002)),
        "high": close * (1 + np.abs(np.random.randn(n) * 0.005)),
        "low": close * (1 - np.abs(np.random.randn(n) * 0.005)),
        "close": close,
        "volume": np.random.uniform(100, 1000, n),
    })
    return df
