from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssetType(str, Enum):
    """The type of the host from which the finding is generated."""

    EC2_INSTANCE = "ec2-instance"

    __str__ = str.__str__


AssetTypeOrStr: TypeAlias = Annotated[AssetType | str, open_enum_validator(AssetType)]
