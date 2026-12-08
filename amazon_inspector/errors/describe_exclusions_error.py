from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeExclusionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeExclusionsError:
    def map(self, status_code: int, content: bytes) -> DescribeExclusionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_exclusions_error_mapper: Final[ErrorMapper[DescribeExclusionsErrorBody]] = _DescribeExclusionsError()
