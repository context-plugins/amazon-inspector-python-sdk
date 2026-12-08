from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForResourceInspector2TagsApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForResourceInspector2TagsApiError:
    def map(self, status_code: int, content: bytes) -> ListTagsForResourceInspector2TagsApiErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_resource_inspector2_tags_api_error_mapper: Final[
    ErrorMapper[ListTagsForResourceInspector2TagsApiErrorBody]
] = _ListTagsForResourceInspector2TagsApiError()
