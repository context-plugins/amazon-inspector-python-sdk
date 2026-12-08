from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAssessmentTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAssessmentTargetsError:
    def map(self, status_code: int, content: bytes) -> DescribeAssessmentTargetsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_assessment_targets_error_mapper: Final[
    ErrorMapper[DescribeAssessmentTargetsErrorBody]
] = _DescribeAssessmentTargetsError()
