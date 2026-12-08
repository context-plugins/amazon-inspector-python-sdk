from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAssessmentTargetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAssessmentTargetError:
    def map(self, status_code: int, content: bytes) -> CreateAssessmentTargetErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_assessment_target_error_mapper: Final[
    ErrorMapper[CreateAssessmentTargetErrorBody]
] = _CreateAssessmentTargetError()
