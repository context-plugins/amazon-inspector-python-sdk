from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .state_inspector2_status_api import StateInspector2StatusApi, StateInspector2StatusApiDict


class ResourceState(SdkBaseModel):
    ec2: StateInspector2StatusApi
    ecr: StateInspector2StatusApi
    lambda_: Optional[StateInspector2StatusApi] = Field(default=UNSET, alias="lambda")
    lambda_code: Optional[StateInspector2StatusApi] = Field(default=UNSET, alias="lambdaCode")
    code_repository: Optional[StateInspector2StatusApi] = Field(default=UNSET, alias="codeRepository")
    ami: Optional[StateInspector2StatusApi] = UNSET


class ResourceStateDict(TypedDict):
    ec2: StateInspector2StatusApiDict
    ecr: StateInspector2StatusApiDict
    lambda_: NotRequired[StateInspector2StatusApiDict]
    lambda_code: NotRequired[StateInspector2StatusApiDict]
    code_repository: NotRequired[StateInspector2StatusApiDict]
    ami: NotRequired[StateInspector2StatusApiDict]
