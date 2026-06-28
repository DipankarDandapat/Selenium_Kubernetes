import json
import os

_ROOT = os.path.dirname(__file__)
_ENV_FILE = os.path.join(_ROOT, "environments.json")


def _load_env_config(env: str) -> dict:
    with open(_ENV_FILE) as f:
        all_configs = json.load(f)
    if env not in all_configs:
        raise ValueError(f"Unknown environment '{env}'. Available: {list(all_configs.keys())}")
    return all_configs[env]


# Active environment — override via ENV var (e.g. ENV=staging)
ACTIVE_ENV = os.getenv("ENV", "dev")
_cfg = _load_env_config(ACTIVE_ENV)

# ── URLs ──────────────────────────────────────────────────────────────────
BASE_URL: str = os.getenv("BASE_URL", _cfg["base_url"])
SAUCEDEMO_URL: str = os.getenv("SAUCEDEMO_URL", _cfg["saucedemo_url"])
SELENIUM_HUB: str = os.getenv("SELENIUM_HUB", _cfg["selenium_hub"])

# ── Timeouts ──────────────────────────────────────────────────────────────
IMPLICIT_WAIT: int = int(os.getenv("IMPLICIT_WAIT", _cfg["implicit_wait"]))
EXPLICIT_WAIT: int = int(os.getenv("EXPLICIT_WAIT", _cfg["explicit_wait"]))

# ── Browser ───────────────────────────────────────────────────────────────
BROWSER: str = os.getenv("BROWSER", _cfg["browser"])

# ── Paths ─────────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(_ROOT)
REPORTS_DIR = os.path.join(PROJECT_ROOT, "reports")
SCREENSHOT_DIR = os.path.join(REPORTS_DIR, "screenshots")
HTML_REPORT_DIR = os.path.join(REPORTS_DIR, "html_reports")
ALLURE_RESULTS_DIR = os.path.join(REPORTS_DIR, "allure-results")
LOGS_DIR = os.path.join(PROJECT_ROOT, "logs")
TEST_DATA_DIR = os.path.join(PROJECT_ROOT, "test_data")
