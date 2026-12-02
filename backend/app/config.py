from pathlib import Path
from pydantic import BaseModel
import os

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"

DATA_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)

class Settings(BaseModel):
    PROJECT_NAME: str = "Cognitive Cyber Immune System (CCIS)"
    PROJECT_SUBTITLE: str = "Behavioral-Contradiction-Based Detection and Counterfactual Reasoning for Valid-Account Cyber Attacks"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR / 'ccis.db'}")
    
    # Contradiction Engine Weights & Thresholds
    WEIGHT_APP_DEV: float = 0.20
    WEIGHT_RESOURCE_DEV: float = 0.20
    WEIGHT_ACTION_DEV: float = 0.15
    WEIGHT_SEQUENCE_DEV: float = 0.20
    WEIGHT_TEMPORAL_DEV: float = 0.10
    WEIGHT_PRIVILEGE_DEV: float = 0.10
    WEIGHT_CONTEXT_DEV: float = 0.05

    # Thresholds
    THRESHOLD_NORMAL: float = 30.0
    THRESHOLD_SUSPICIOUS: float = 60.0
    THRESHOLD_HIGH: float = 80.0
    
    # Risk Engine Contribution Weights
    WEIGHT_ANOMALY_SCORE: float = 0.20
    WEIGHT_SEQUENCE_SCORE: float = 0.25
    WEIGHT_CONTRADICTION_SCORE: float = 0.35
    WEIGHT_RESOURCE_SENSITIVITY: float = 0.10
    WEIGHT_CONTEXT_CONFIDENCE: float = 0.10

settings = Settings()

