from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_state import ResourceState, ResourceStateDict
from .state_inspector2_status_api import StateInspector2StatusApi, StateInspector2StatusApiDict


class AccountState(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID."""

    state: StateInspector2StatusApi
    resource_state: ResourceState = Field(alias="resourceState")


class AccountStateDict(TypedDict):
    account_id: str
    state: StateInspector2StatusApiDict
    resource_state: ResourceStateDict
