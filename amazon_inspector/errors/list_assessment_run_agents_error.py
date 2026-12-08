from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAssessmentRunAgentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAssessmentRunAgentsError:
    def map(self, status_code: int, content: bytes) -> ListAssessmentRunAgentsErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_assessment_run_agents_error_mapper: Final[
    ErrorMapper[ListAssessmentRunAgentsErrorBody]
] = _ListAssessmentRunAgentsError()
