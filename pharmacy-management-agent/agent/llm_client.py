import json
import logging
from pathlib import Path
from datetime import datetime
from openai import OpenAI
import yaml

logger = logging.getLogger(__name__)
_settings = None
_client = None


def _load_settings():
    global _settings
    if _settings is None:
        with open(Path(__file__).parent.parent / "config" / "settings.yaml") as f:
            _settings = yaml.safe_load(f)
    return _settings


def chat(system_prompt: str, user_message: str) -> str:
    global _client
    s = _load_settings()
    if _client is None:
        _client = OpenAI(api_key=s["deepseek"]["api_key"], base_url=s["deepseek"]["base_url"])
    try:
        response = _client.chat.completions.create(
            model=s["deepseek"]["model"],
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.2,
        )
        result = response.choices[0].message.content
        Path("logs").mkdir(exist_ok=True)
        with open("logs/llm_audit.jsonl", "a") as f:
            f.write(json.dumps({"ts": datetime.utcnow().isoformat(), "response": result[:150]}) + "\n")
        return result
    except Exception as e:
        logger.error(f"DeepSeek error: {e}")
        return f"[LLM_ERROR] {e}"
