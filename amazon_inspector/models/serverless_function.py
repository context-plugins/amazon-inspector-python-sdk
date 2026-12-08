from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ServerlessFunction(SdkBaseModel):
    serverless_function_name: Optional[str] = Field(default=UNSET, alias="serverlessFunctionName")
    """The name of the serverless function."""

    runtime: Optional[str] = UNSET
    """The runtime of the serverless function."""

    version: Optional[str] = UNSET
    """The version of the serverless function."""

    code_digest: Optional[str] = Field(default=UNSET, alias="codeDigest")
    """The code digest of the serverless function."""

    last_modified_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedAt")
    """The date and time the serverless function was last modified."""

    network_id: Optional[str] = Field(default=UNSET, alias="networkId")
    """The network ID associated with the serverless function."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The subnet IDs associated with the serverless function."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The security group IDs associated with the serverless function."""

    execution_role: Optional[str] = Field(default=UNSET, alias="executionRole")
    """The execution role of the serverless function."""

    package_type: Optional[str] = Field(default=UNSET, alias="packageType")
    """The package type of the serverless function."""

    architectures: Optional[list[str]] = UNSET
    """The architectures of the serverless function."""

    layers: Optional[list[str]] = UNSET
    """The layers of the serverless function."""


class ServerlessFunctionDict(TypedDict):
    serverless_function_name: NotRequired[str]
    runtime: NotRequired[str]
    version: NotRequired[str]
    code_digest: NotRequired[str]
    last_modified_at: NotRequired[RFC3339DateTime]
    network_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    execution_role: NotRequired[str]
    package_type: NotRequired[str]
    architectures: NotRequired[list[str]]
    layers: NotRequired[list[str]]
