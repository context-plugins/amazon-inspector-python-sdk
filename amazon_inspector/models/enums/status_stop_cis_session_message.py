from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStopCisSessionMessage(str, Enum):
    """The status of the message."""

    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    INTERRUPTED = "INTERRUPTED"
    UNSUPPORTED_OS = "UNSUPPORTED_OS"

    __str__ = str.__str__


StatusStopCisSessionMessageOrStr: TypeAlias = Annotated[
    StatusStopCisSessionMessage | str, open_enum_validator(StatusStopCisSessionMessage)
]
