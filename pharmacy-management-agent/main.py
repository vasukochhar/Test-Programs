import logging
import json
from agent.orchestrator import run_inventory_assessment, answer_query

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  PHARMACY MANAGEMENT AGENT - DeepSeek Powered")
    print("=" * 60)

    print("\n[1] Running Inventory Assessment...")
    result = run_inventory_assessment()
    print(f"\nCritical Items : {result['critical_count']}")
    print(f"Reorder Now    : {result['reorder_now_count']}")
    print(f"\nBriefing:\n{result['briefing']}")
    for action in result.get("recommended_actions", []):
        print(f"  ► {action}")

    print("\n[2] Natural Language Query...")
    question = "What is the current reorder status for Metformin?"
    print(f"Q: {question}")
    answer = answer_query(question)
    print(f"A: {answer}")
