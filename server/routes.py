from fastapi import APIRouter, HTTPException
from .mock_data import BUILDS, LOGS, COMMITS

router = APIRouter()

@router.get("/builds/{build_id}")
def get_build_status(build_id: str):
    if build_id not in BUILDS:
        raise HTTPException(404, "Build not found")
    print(build_id, BUILDS[build_id])
    return BUILDS[build_id]


@router.get("/builds/{build_id}/logs")
def get_failure_logs(build_id: str):
    print(build_id)
    if build_id not in LOGS:
        raise HTTPException(404, "Logs not found")
    print(build_id, LOGS[build_id])
    return LOGS[build_id]

@router.get("/commits/{commit_id}")
def inspect_commit(commit_id: str):
    if commit_id not in COMMITS:
        raise HTTPException(404, "Commit not found")

    return COMMITS[commit_id]