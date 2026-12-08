from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PreviewStatus(str, Enum):
    """Specifies the status of the request to generate an exclusions preview."""

    WORK_IN_PROGRESS = "WORK_IN_PROGRESS"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


PreviewStatusOrStr: TypeAlias = Annotated[PreviewStatus | str, open_enum_validator(PreviewStatus)]
