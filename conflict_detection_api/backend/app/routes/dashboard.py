import json
from pathlib import Path

from fastapi import APIRouter, Request

from app.core.config import get_settings

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("")
def get_dashboard(request: Request) -> dict:
    path = Path(get_settings().dashboard_data_path)
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    insights = request.app.state.insights
    high = sum(1 for item in insights if item["response"]["conflict"]["severity"] == "High")
    medium = sum(1 for item in insights if item["response"]["conflict"]["severity"] == "Medium")
    low = sum(1 for item in insights if item["response"]["conflict"]["severity"] == "Low")

    risk_score = min(1.0, (high * 0.5 + medium * 0.3 + low * 0.1) / max(1, len(insights)))
    if risk_score >= 0.67:
        risk = "High"
    elif risk_score >= 0.34:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "project_info": data.get("project_info", {}),
        "sustainability": data.get("sustainability", {}),
        "progress": data.get("progress", {}),
        "risk": {"level": risk, "score": round(risk_score, 2), "counts": {"high": high, "medium": medium, "low": low}},
    }
