# app/schemas.py
# Pydantic v2 schemas: what the API accepts and returns.

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Status(str, Enum):
    open = "open"
    in_progress = "in_progress"
    resolved = "resolved"
    closed = "closed"


class Category(str, Enum):
    Bug = "Bug"
    UI = "UI"
    Performance = "Performance"
    Security = "Security"
    Data = "Data"
    Other = "Other"  # fallback when no rule matches


class Severity(str, Enum):
    High = "High"
    Medium = "Medium"
    Low = "Low"


class IssueCreate(BaseModel):
    """Body of POST /issues. category/severity are NOT accepted: triage sets them."""

    # strip spaces first, so "     " fails the length checks
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=1)  # not empty


class IssueUpdate(BaseModel):
    """Body of PATCH /issues/{id}. Every field is optional."""

    # use_enum_values: status arrives in crud as a plain string like "resolved"
    model_config = ConfigDict(str_strip_whitespace=True, use_enum_values=True)

    title: Optional[str] = Field(default=None, min_length=5, max_length=100)
    description: Optional[str] = Field(default=None, min_length=1)
    status: Optional[Status] = None


class IssueRead(BaseModel):
    """Response shape. from_attributes lets Pydantic read the SQLAlchemy object."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    category: Category
    severity: Severity
    status: Status
    created_at: datetime
    updated_at: datetime
