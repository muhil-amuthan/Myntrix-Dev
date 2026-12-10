from fastapi import Depends, FastAPI, HTTPException
from .agent import process_issue
from .config import get_settings
from .schemas import RunRequest, RunResponse
from .security import require_api_key

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0", description="Human-reviewed GitHub issue-to-PR coding agent.")


@app.get("/")
def root():
    return {"name": settings.app_name, "status": "online", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok", "service": "myntrix-dev"}


@app.post("/runs", response_model=RunResponse, dependencies=[Depends(require_api_key)])
def create_run(payload: RunRequest):
    try:
        return process_issue(payload.repository, payload.issue_number)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
