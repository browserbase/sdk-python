# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["Inbox"]


class Inbox(BaseModel):
    """A receive-only email address on one of the project's verified domains."""

    id: str
    """Unique identifier for the inbox."""

    address: str
    """The inbox's email address, lowercase."""

    created_at: datetime = FieldInfo(alias="createdAt")

    domain: str
    """The verified domain the address is on."""

    name: Optional[str] = None
    """Display name for the inbox."""

    project_id: str = FieldInfo(alias="projectId")
    """The project the inbox belongs to."""

    updated_at: datetime = FieldInfo(alias="updatedAt")
