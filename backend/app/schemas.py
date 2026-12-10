from pydantic import BaseModel, Field


class RunRequest(BaseModel):
    repository: str = Field(pattern=r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
    issue_number: int = Field(gt=0)


class RunResponse(BaseModel):
    status: str
    message: str
    issue_url: str | None = None
    pull_request_url: str | None = None
    branch: str | None = None
    changed_files: list[str] = []
    checks: list[str] = []
