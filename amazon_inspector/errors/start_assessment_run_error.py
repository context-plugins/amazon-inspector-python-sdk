from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartAssessmentRunErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartAssessmentRunError:
    def map(self, status_code: int, content: bytes) -> StartAssessmentRunErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_assessment_run_error_mapper: Final[ErrorMapper[StartAssessmentRunErrorBody]] = _StartAssessmentRunError()
