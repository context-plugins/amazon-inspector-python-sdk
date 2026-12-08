from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAssessmentRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAssessmentRunError:
    def map(self, status_code: int, content: bytes) -> DeleteAssessmentRunErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_assessment_run_error_mapper: Final[ErrorMapper[DeleteAssessmentRunErrorBody]] = _DeleteAssessmentRunError()
