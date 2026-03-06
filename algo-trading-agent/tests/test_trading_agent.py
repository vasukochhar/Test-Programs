import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pandas as pd
from agent.market_data import generate_mock_ohlcv
from agent.strategy import compute_ema, compute_rsi, generate_signal
from agent.risk_manager import RiskManager, kelly_fraction


def test_generate_mock_ohlcv():
    df = generate_mock_ohlcv(n=50)
    assert len(df) == 50
    assert "close" in df.columns
    assert "volume" in df.columns


def test_ema_computation():
    df = generate_mock_ohlcv(n=50)
    ema = compute_ema(df["close"], 9)
    assert len(ema) == 50
    assert not ema.isna().all()


def test_rsi_computation():
    df = generate_mock_ohlcv(n=50)
    rsi = compute_rsi(df["close"], 14)
    valid = rsi.dropna()
    assert (valid >= 0).all() and (valid <= 100).all()


def test_signal_generation():
    df = generate_mock_ohlcv(n=60)
    result = generate_signal(df)
    assert result["signal"] in ("BUY", "SELL", "HOLD")
    assert "rsi" in result
    assert "close" in result


def test_kelly_fraction():
    f = kelly_fraction(win_rate=0.55, payout_ratio=1.5)
    assert 0.0 <= f <= 1.0


def test_kelly_negative_edge():
    # When win_rate very low, result should be 0 (never bet)
    f = kelly_fraction(win_rate=0.3, payout_ratio=1.0)
    assert f == 0.0
