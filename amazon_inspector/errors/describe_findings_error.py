from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFindingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFindingsError:
    def map(self, status_code: int, content: bytes) -> DescribeFindingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_findings_error_mapper: Final[ErrorMapper[DescribeFindingsErrorBody]] = _DescribeFindingsError()
