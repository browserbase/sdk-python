# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ...._models import BaseModel

__all__ = ["InboxMessage"]


class InboxMessage(BaseModel):
    """An email the inbox received in the last 24 hours."""

    id: str
    """The received email's ID. Each delivery to an inbox has its own ID."""

    body_omitted: bool = FieldInfo(alias="bodyOmitted")
    """true when the HTML, and maybe the text, was too large to store."""

    code: Optional[str] = None
    """The verification code found in the email. null when there is none."""

    from_: str = FieldInfo(alias="from")
    """The sender as the email gives it, such as "Stripe <noreply@stripe.com>"."""

    html: Optional[str] = None
    """The HTML body. null when there is none or it was omitted."""

    received_at: datetime = FieldInfo(alias="receivedAt")

    stored_at: datetime = FieldInfo(alias="storedAt")
    """When the inbox stored the email.

    To poll, save the newest storedAt from the first page, page until `nextCursor`
    is null, then pass that storedAt as the next storedAfter.
    """

    subject: str

    text: Optional[str] = None
    """The plain-text body. null when there is none or it was omitted."""

    to: List[str]
    """The inbox address this delivery went to. Always exactly one item."""
