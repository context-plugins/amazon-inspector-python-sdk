from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAssessmentTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAssessmentTemplateError:
    def map(self, status_code: int, content: bytes) -> DeleteAssessmentTemplateErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_assessment_template_error_mapper: Final[
    ErrorMapper[DeleteAssessmentTemplateErrorBody]
] = _DeleteAssessmentTemplateError()
