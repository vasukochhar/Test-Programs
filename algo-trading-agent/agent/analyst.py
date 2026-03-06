import logging
from typing import Dict, Any
from agent.llm_client import chat

logger = logging.getLogger(__name__)

RATIONALE_SYSTEM = """You are an expert cryptocurrency trading analyst.
You receive technical indicator data and a trading signal.
Write a concise, professional trade rationale (3-4 sentences) explaining why this signal was generated.
Include relevant indicator values and market context.
Also output a risk note if applicable."""

JOURNAL_SYSTEM = """You are a trading journal AI.
You receive today's trading session summary (trades, P&L, signals).
Write a concise end-of-day journal entry (5-7 sentences) analyzing performance,
what worked, what didn't, and a recommendation for tomorrow."""

CIRCUIT_SYSTEM = """You are a risk management AI.
A circuit breaker was triggered due to excessive daily losses.
Write a brief, professional alert message explaining what happened and
recommending the trader review their strategy before resuming."""


def narrate_trade(signal_data: Dict[str, Any]) -> str:
    user_msg = f"""
Signal: {signal_data['signal']}
Price: ${signal_data['close']:,.2f}
EMA Fast ({signal_data.get('ema_fast_period', 9)}): {signal_data['ema_fast']}
EMA Slow ({signal_data.get('ema_slow_period', 21)}): {signal_data['ema_slow']}
RSI (14): {signal_data['rsi']}
Timestamp: {signal_data['timestamp']}

Write the trade rationale.
"""
    return chat(RATIONALE_SYSTEM, user_msg)


def write_daily_journal(session_summary: Dict[str, Any]) -> str:
    import json
    user_msg = f"Session Summary:\n{json.dumps(session_summary, indent=2)}"
    return chat(JOURNAL_SYSTEM, user_msg)


def narrate_circuit_breaker(daily_pnl: float, limit_pct: float) -> str:
    user_msg = f"Daily P&L: ${daily_pnl:.2f}. Loss limit was {limit_pct}% of capital."
    return chat(CIRCUIT_SYSTEM, user_msg)
