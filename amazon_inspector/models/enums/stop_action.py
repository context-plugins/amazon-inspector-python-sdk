from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StopAction(str, Enum):
    """An input option that can be set to either START_EVALUATION or SKIP_EVALUATION. START_EVALUATION (the default
    value), stops the AWS agent from collecting data and begins the results evaluation and the findings generation
    process. SKIP_EVALUATION cancels the assessment run immediately, after which no findings are generated."""

    START_EVALUATION = "START_EVALUATION"
    SKIP_EVALUATION = "SKIP_EVALUATION"

    __str__ = str.__str__


StopActionOrStr: TypeAlias = Annotated[StopAction | str, open_enum_validator(StopAction)]
