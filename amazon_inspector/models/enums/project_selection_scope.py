from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProjectSelectionScope(str, Enum):
    """The scope of projects to be selected for scanning within the integrated repositories. Setting the value to ALL
    applies the scope settings to all existing and future projects imported into Amazon Inspector."""

    ALL = "ALL"

    __str__ = str.__str__


ProjectSelectionScopeOrStr: TypeAlias = Annotated[
    ProjectSelectionScope | str, open_enum_validator(ProjectSelectionScope)
]
