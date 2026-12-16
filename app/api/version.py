"""HTTP endpoint for the application version."""

from fastapi import APIRouter, Request

from app.schemas.version import VersionResponse


router = APIRouter()


@router.get("/version")
def get_version(request: Request) -> VersionResponse:
    """Return the version configured on the FastAPI application."""
    return VersionResponse(version=request.app.version)
