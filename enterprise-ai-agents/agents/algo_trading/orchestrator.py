import logging
from agents.shared.config import settings
from agents.algo_trading.market_data import generate_mock_ohlcv
from agents.algo_trading.strategy import generate_signal
from agents.algo_trading.risk_manager import RiskManager
from agents.algo_trading.analyst import narrate_trade, write_daily_journal, narrate_circuit_breaker

logger = logging.getLogger(__name__)


def run(verbose: bool = True) -> dict:
    strat = settings["strategy"]
    df = generate_mock_ohlcv(n=100)

    risk = RiskManager(settings)
    capital = settings["trading"]["initial_capital"]
    trades = []

    for i in range(len(df) - 10, len(df)):
        window = df.iloc[:i + 1]
        if len(window) < strat["ema_slow"] + 5:
            continue

        if risk.check_circuit_breaker(capital):
            msg = narrate_circuit_breaker(risk.daily_pnl, settings["risk"]["daily_loss_limit_percent"])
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
        "pair": settings["trading"]["pair"],
        "total_trades": len(trades),
        "capital": capital,
        "daily_pnl": risk.daily_pnl,
    })
    return {"status": "COMPLETE", "trades": trades, "daily_journal": journal}
