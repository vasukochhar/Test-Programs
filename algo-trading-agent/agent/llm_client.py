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


def chat(system_prompt: str, user_message: str) -> str:
    global _client
    s = _load_settings()
    if _client is None:
        _client = OpenAI(api_key=s["deepseek"]["api_key"], base_url=s["deepseek"]["base_url"])
    model = s["deepseek"]["model"]
    try:
        response = _client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.2,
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
    with open(log_path, "a") as f:
        f.write(json.dumps({
            "timestamp": datetime.utcnow().isoformat(),
            "model": model,
            "system_snippet": system[:150],
            "user_snippet": user[:150],
            "response_snippet": response[:150],
        }) + "\n")
