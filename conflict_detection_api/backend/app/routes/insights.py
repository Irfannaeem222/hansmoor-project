from fastapi import APIRouter, Request

router = APIRouter(prefix="/insights", tags=["insights"])


@router.get("")
def get_insights(request: Request) -> dict:
    return {"insights": request.app.state.insights}
