from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeResourceGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeResourceGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeResourceGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_resource_groups_error_mapper: Final[
    ErrorMapper[DescribeResourceGroupsErrorBody]
] = _DescribeResourceGroupsError()
