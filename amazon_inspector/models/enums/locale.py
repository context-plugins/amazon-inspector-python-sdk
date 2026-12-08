from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Locale(str, Enum):
    """The locale into which you want to translate a finding description, recommendation, and the short description that
    identifies the finding."""

    EN_US = "EN_US"

    __str__ = str.__str__


LocaleOrStr: TypeAlias = Annotated[Locale | str, open_enum_validator(Locale)]
