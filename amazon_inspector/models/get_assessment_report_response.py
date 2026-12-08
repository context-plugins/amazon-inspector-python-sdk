from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_inspector2_operations_api import StatusInspector2OperationsApiOrStr


class GetAssessmentReportResponse(SdkBaseModel):
    status: StatusInspector2OperationsApiOrStr
    """Specifies the status of the request to generate an assessment report."""

    url: Optional[str] = UNSET
    """Specifies the URL where you can find the generated assessment report. This parameter is only returned if the
    report is successfully generated."""


class GetAssessmentReportResponseDict(TypedDict):
    status: StatusInspector2OperationsApiOrStr
    url: NotRequired[str]
