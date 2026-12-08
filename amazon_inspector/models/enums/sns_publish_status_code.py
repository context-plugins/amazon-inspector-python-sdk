from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SnsPublishStatusCode(str, Enum):
    """The status code of the SNS notification."""

    SUCCESS = "SUCCESS"
    TOPIC_DOES_NOT_EXIST = "TOPIC_DOES_NOT_EXIST"
    ACCESS_DENIED = "ACCESS_DENIED"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


SnsPublishStatusCodeOrStr: TypeAlias = Annotated[SnsPublishStatusCode | str, open_enum_validator(SnsPublishStatusCode)]
