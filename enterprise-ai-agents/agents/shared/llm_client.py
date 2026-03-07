import json
import re
import logging
from datetime import datetime
from openai import OpenAI
from agents.shared.config import settings, LOGS_DIR

logger = logging.getLogger(__name__)
_client = None


def chat(system_prompt: str, user_message: str) -> str:
    global _client
    s = settings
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


def _log(system: str, user: str, response: str, model: str):
    log_path = LOGS_DIR / "llm_audit.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "a") as f:
        f.write(json.dumps({
            "timestamp": datetime.utcnow().isoformat(),
            "model": model,
            "system_snippet": system[:150],
            "user_snippet": user[:150],
            "response_snippet": response[:150],
        }) + "\n")


def parse_json(raw: str) -> dict:
    """
    Robustly parse JSON from an LLM response.
    Strips markdown code fences (```json ... ```) if present,
    then attempts json.loads. Returns None on failure.
    """
    text = raw.strip()
    # Remove ```json ... ``` or ``` ... ``` fences
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None
