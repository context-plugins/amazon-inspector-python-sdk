from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAssessmentTargetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAssessmentTargetError:
    def map(self, status_code: int, content: bytes) -> UpdateAssessmentTargetErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_assessment_target_error_mapper: Final[
    ErrorMapper[UpdateAssessmentTargetErrorBody]
] = _UpdateAssessmentTargetError()
