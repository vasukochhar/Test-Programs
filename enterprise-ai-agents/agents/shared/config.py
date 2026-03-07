from pathlib import Path
import yaml

PROJECT_ROOT = Path(__file__).parent.parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "settings.yaml"
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"


def load_settings():
    with open(CONFIG_PATH) as f:
        return yaml.safe_load(f)


settings = load_settings()
