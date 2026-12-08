from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocaleInspector2OperationsApi(str, Enum):
    """The locale into which you want to translate the exclusion's title, description, and recommendation."""

    EN_US = "EN_US"

    __str__ = str.__str__


LocaleInspector2OperationsApiOrStr: TypeAlias = Annotated[
    LocaleInspector2OperationsApi | str, open_enum_validator(LocaleInspector2OperationsApi)
]
