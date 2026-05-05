from fastapi import APIRouter, Query, Request

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("")
def get_notifications(request: Request, role: str = Query(..., description="Caller role")) -> dict:
    if role != "Project Owner":
        return {"notifications": []}
    return {"notifications": request.app.state.notifications}
