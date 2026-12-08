from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddAttributesToFindingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddAttributesToFindingsError:
    def map(self, status_code: int, content: bytes) -> AddAttributesToFindingsErrorBody:
        match status_code:
            case 400 | 403 | 500 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_attributes_to_findings_error_mapper: Final[
    ErrorMapper[AddAttributesToFindingsErrorBody]
] = _AddAttributesToFindingsError()
