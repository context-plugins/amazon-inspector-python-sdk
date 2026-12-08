from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFindingsInspector2FindingsApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFindingsInspector2FindingsApiError:
    def map(self, status_code: int, content: bytes) -> ListFindingsInspector2FindingsApiErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_findings_inspector2_findings_api_error_mapper: Final[
    ErrorMapper[ListFindingsInspector2FindingsApiErrorBody]
] = _ListFindingsInspector2FindingsApiError()
