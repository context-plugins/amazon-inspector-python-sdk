from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAssessmentRunsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAssessmentRunsError:
    def map(self, status_code: int, content: bytes) -> ListAssessmentRunsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_assessment_runs_error_mapper: Final[ErrorMapper[ListAssessmentRunsErrorBody]] = _ListAssessmentRunsError()
