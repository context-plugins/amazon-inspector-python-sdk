from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocaleDescribeRulesPackagesRequest(str, Enum):
    """The locale that you want to translate a rules package description into."""

    EN_US = "EN_US"

    __str__ = str.__str__


LocaleDescribeRulesPackagesRequestOrStr: TypeAlias = Annotated[
    LocaleDescribeRulesPackagesRequest | str, open_enum_validator(LocaleDescribeRulesPackagesRequest)
]
