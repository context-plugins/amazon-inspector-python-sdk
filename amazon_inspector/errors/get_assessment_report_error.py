from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAssessmentReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAssessmentReportError:
    def map(self, status_code: int, content: bytes) -> GetAssessmentReportErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_assessment_report_error_mapper: Final[ErrorMapper[GetAssessmentReportErrorBody]] = _GetAssessmentReportError()
