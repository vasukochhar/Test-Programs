import json
import os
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
        config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
        with open(config_path) as f:
            _settings = yaml.safe_load(f)
    return _settings


def get_client() -> OpenAI:
    global _client
    if _client is None:
        s = _load_settings()
        _client = OpenAI(api_key=s["deepseek"]["api_key"], base_url=s["deepseek"]["base_url"])
    return _client


def chat(system_prompt: str, user_message: str) -> str:
    s = _load_settings()
    model = s["deepseek"]["model"]
    try:
        response = get_client().chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.1,
        )
        result = response.choices[0].message.content
        _log(system_prompt, user_message, result, model)
        return result
    except Exception as e:
        logger.error(f"DeepSeek error: {e}")
        return f"[LLM_ERROR] {e}"


def _log(system, user, response, model):
    log_path = Path("logs/llm_audit.jsonl")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "model": model,
        "system_snippet": system[:150],
        "user_snippet": user[:150],
        "response_snippet": response[:150],
    }
    with open(log_path, "a") as f:
        f.write(json.dumps(entry) + "\n")
