import json
import os
import logging
from pathlib import Path
from datetime import datetime
from openai import OpenAI
from agent.config_loader import settings

logger = logging.getLogger(__name__)

_client = None

def get_client() -> OpenAI:
    global _client
    if _client is None:
        api_key = settings["deepseek"]["api_key"]
        base_url = settings["deepseek"]["base_url"]
        _client = OpenAI(api_key=api_key, base_url=base_url)
    return _client


def chat(system_prompt: str, user_message: str, model: str = None) -> str:
    """Send a chat request to DeepSeek and return the response text."""
    model = model or settings["deepseek"]["model"]
    client = get_client()
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.2,
        )
        result = response.choices[0].message.content
        _log_llm_call(system_prompt, user_message, result, model)
        return result
    except Exception as e:
        logger.error(f"DeepSeek API call failed: {e}")
        return f"[LLM_ERROR] {str(e)}"


def _log_llm_call(system: str, user: str, response: str, model: str):
    """Append LLM interaction to audit log."""
    log_path = Path("logs/llm_audit.jsonl")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "model": model,
        "system_prompt_snippet": system[:200],
        "user_message_snippet": user[:200],
        "response_snippet": response[:200],
    }
    with open(log_path, "a") as f:
        f.write(json.dumps(entry) + "\n")
