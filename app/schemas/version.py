"""Response schema for the application version."""

from pydantic import BaseModel


class VersionResponse(BaseModel):
    """The version exposed by the API."""

    version: str
