from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACT_DIR = BASE_DIR / "artifacts"

DEFAULT_SERVICE_LEVEL = 0.95
LEAD_TIME_DAYS = 7