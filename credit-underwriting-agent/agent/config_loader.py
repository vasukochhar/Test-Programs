import yaml
import os
from pathlib import Path

def load_settings():
    config_path = Path(__file__).parent.parent / "config" / "settings.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)

settings = load_settings()
