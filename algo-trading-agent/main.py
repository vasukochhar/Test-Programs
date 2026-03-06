import logging
from agent.orchestrator import run

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  ALGO TRADING AGENT - DeepSeek Powered (Paper Mode)")
    print("=" * 60 + "\n")
    result = run(verbose=True)
    print(f"\nStatus: {result['status']}")
    print(f"Total Trades: {len(result.get('trades', []))}")
    if "daily_journal" in result:
        print(f"\nDaily Journal:\n{result['daily_journal']}")
