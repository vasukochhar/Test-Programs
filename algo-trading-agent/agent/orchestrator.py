import logging
import yaml
from pathlib import Path
from agent.market_data import generate_mock_ohlcv
from agent.strategy import generate_signal
from agent.risk_manager import RiskManager
from agent.analyst import narrate_trade, write_daily_journal, narrate_circuit_breaker

logger = logging.getLogger(__name__)


def _load_config():
    config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
    with open(config_path) as f:
        return yaml.safe_load(f)


def run(verbose: bool = True) -> dict:
    config = _load_config()
    strat = config["strategy"]
    df = generate_mock_ohlcv(n=100)

    risk = RiskManager(config)
    capital = config["trading"]["initial_capital"]
    trades = []

    # Simulate processing last 10 candles
    for i in range(len(df) - 10, len(df)):
        window = df.iloc[:i+1]
        if len(window) < strat["ema_slow"] + 5:
            continue

        if risk.check_circuit_breaker(capital):
            msg = narrate_circuit_breaker(risk.daily_pnl, config["risk"]["daily_loss_limit_percent"])
            return {"status": "HALTED", "reason": msg, "trades": trades}

        signal_data = generate_signal(
            window,
            ema_fast=strat["ema_fast"],
            ema_slow=strat["ema_slow"],
            rsi_period=strat["rsi_period"],
        )

        if signal_data["signal"] != "HOLD":
            size = risk.position_size(capital, signal_data["close"])
            rationale = narrate_trade(signal_data)
            trade = {
                "signal": signal_data["signal"],
                "price": signal_data["close"],
                "size": size,
                "timestamp": signal_data["timestamp"],
                "rationale": rationale,
            }
            trades.append(trade)
            if verbose:
                print(f"\n[{signal_data['signal']}] ${signal_data['close']:,.2f} | RSI: {signal_data['rsi']}")
                print(f"Rationale: {rationale[:200]}")

    journal = write_daily_journal({
        "pair": config["trading"]["pair"],
        "total_trades": len(trades),
        "capital": capital,
        "daily_pnl": risk.daily_pnl,
    })
    return {"status": "COMPLETE", "trades": trades, "daily_journal": journal}
