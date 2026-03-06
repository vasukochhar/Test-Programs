import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


def kelly_fraction(win_rate: float, payout_ratio: float) -> float:
    """Compute Kelly Criterion optimal bet fraction."""
    q = 1 - win_rate
    f = (payout_ratio * win_rate - q) / payout_ratio
    return max(0.0, min(f, 1.0))  # clamp to [0,1]


class RiskManager:
    def __init__(self, config: dict):
        self.max_spread_pct = config["risk"]["max_spread_percent"]
        self.daily_loss_limit_pct = config["risk"]["daily_loss_limit_percent"]
        self.kelly_win_rate = config["risk"]["kelly_win_rate"]
        self.kelly_payout = config["risk"]["kelly_payout_ratio"]
        self.max_fraction = config["risk"]["max_position_fraction"]
        self.initial_capital = config["trading"]["initial_capital"]
        self.daily_pnl = 0.0
        self.circuit_broken = False

    def check_spread(self, bid: float, ask: float) -> bool:
        spread_pct = (ask - bid) / bid * 100
        if spread_pct > self.max_spread_pct:
            logger.warning(f"Spread {spread_pct:.2f}% > max {self.max_spread_pct}% - trade aborted")
            return False
        return True

    def position_size(self, capital: float, price: float) -> float:
        f = kelly_fraction(self.kelly_win_rate, self.kelly_payout)
        f = min(f, self.max_fraction)
        usd_to_risk = capital * f
        return round(usd_to_risk / price, 6)

    def check_circuit_breaker(self, capital: float) -> bool:
        loss_pct = self.daily_pnl / self.initial_capital * 100
        if loss_pct <= -self.daily_loss_limit_pct:
            self.circuit_broken = True
            logger.error(f"Circuit breaker triggered! Daily loss: {loss_pct:.2f}%")
        return self.circuit_broken

    def record_pnl(self, pnl: float):
        self.daily_pnl += pnl
