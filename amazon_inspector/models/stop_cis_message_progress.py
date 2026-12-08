from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopCisMessageProgress(SdkBaseModel):
    total_checks: Optional[int] = Field(default=UNSET, alias="totalChecks")
    """The progress' total checks."""

    successful_checks: Optional[int] = Field(default=UNSET, alias="successfulChecks")
    """The progress' successful checks."""

    failed_checks: Optional[int] = Field(default=UNSET, alias="failedChecks")
    """The progress' failed checks."""

    not_evaluated_checks: Optional[int] = Field(default=UNSET, alias="notEvaluatedChecks")
    """The progress' not evaluated checks."""

    unknown_checks: Optional[int] = Field(default=UNSET, alias="unknownChecks")
    """The progress' unknown checks."""

    not_applicable_checks: Optional[int] = Field(default=UNSET, alias="notApplicableChecks")
    """The progress' not applicable checks."""

    informational_checks: Optional[int] = Field(default=UNSET, alias="informationalChecks")
    """The progress' informational checks."""

    error_checks: Optional[int] = Field(default=UNSET, alias="errorChecks")
    """The progress' error checks."""


class StopCisMessageProgressDict(TypedDict):
    total_checks: NotRequired[int]
    successful_checks: NotRequired[int]
    failed_checks: NotRequired[int]
    not_evaluated_checks: NotRequired[int]
    unknown_checks: NotRequired[int]
    not_applicable_checks: NotRequired[int]
    informational_checks: NotRequired[int]
    error_checks: NotRequired[int]
