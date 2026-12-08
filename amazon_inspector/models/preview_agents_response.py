from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_preview import AgentPreview, AgentPreviewDict


class PreviewAgentsResponse(SdkBaseModel):
    agent_previews: list[AgentPreview] = Field(alias="agentPreviews")
    """The resulting list of agents."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When a response is generated, if there is more data to be listed, this parameter is present in the response and
    contains the value to use for the nextToken parameter in a subsequent pagination request. If there is no more data
    to be listed, this parameter is set to null."""


class PreviewAgentsResponseDict(TypedDict):
    agent_previews: list[AgentPreviewDict]
    next_token: NotRequired[str]
