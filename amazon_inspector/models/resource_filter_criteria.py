from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_map_filter import ResourceMapFilter, ResourceMapFilterDict
from .resource_string_filter import ResourceStringFilter, ResourceStringFilterDict


class ResourceFilterCriteria(SdkBaseModel):
    account_id: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="accountId")
    """The account IDs used as resource filter criteria."""

    resource_id: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="resourceId")
    """The resource IDs used as resource filter criteria."""

    resource_type: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="resourceType")
    """The resource types used as resource filter criteria."""

    ecr_repository_name: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="ecrRepositoryName")
    """The ECR repository names used as resource filter criteria."""

    lambda_function_name: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="lambdaFunctionName")
    """The Amazon Web Services Lambda function name used as resource filter criteria."""

    ecr_image_tags: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="ecrImageTags")
    """The ECR image tags used as resource filter criteria."""

    ec2_instance_tags: Optional[list[ResourceMapFilter]] = Field(default=UNSET, alias="ec2InstanceTags")
    """The EC2 instance tags used as resource filter criteria."""

    lambda_function_tags: Optional[list[ResourceMapFilter]] = Field(default=UNSET, alias="lambdaFunctionTags")
    """The Amazon Web Services Lambda function tags used as resource filter criteria."""

    cloud_provider: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="cloudProvider")
    """The cloud providers used as resource filter criteria."""

    cloud_provider_account_id: Optional[list[ResourceStringFilter]] = Field(
        default=UNSET, alias="cloudProviderAccountId"
    )
    """The cloud provider account IDs used as resource filter criteria."""

    cloud_provider_org_id: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="cloudProviderOrgId")
    """The cloud provider organization IDs used as resource filter criteria."""

    cloud_provider_region: Optional[list[ResourceStringFilter]] = Field(default=UNSET, alias="cloudProviderRegion")
    """The cloud provider regions used as resource filter criteria."""

    cloud_vm_instance_tags: Optional[list[ResourceMapFilter]] = Field(default=UNSET, alias="cloudVmInstanceTags")
    """The cloud VM instance tags used as resource filter criteria."""

    cloud_container_image_tags: Optional[list[ResourceStringFilter]] = Field(
        default=UNSET, alias="cloudContainerImageTags"
    )
    """The cloud container image tags used as resource filter criteria."""

    cloud_container_repository_name: Optional[list[ResourceStringFilter]] = Field(
        default=UNSET, alias="cloudContainerRepositoryName"
    )
    """The cloud container repository names used as resource filter criteria."""

    cloud_container_registry_name: Optional[list[ResourceStringFilter]] = Field(
        default=UNSET, alias="cloudContainerRegistryName"
    )
    """The cloud container registry names used as resource filter criteria."""

    cloud_serverless_function_name: Optional[list[ResourceStringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionName"
    )
    """The cloud serverless function names used as resource filter criteria."""

    cloud_serverless_function_runtime: Optional[list[ResourceStringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionRuntime"
    )
    """The cloud serverless function runtimes used as resource filter criteria."""

    cloud_serverless_function_tags: Optional[list[ResourceMapFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionTags"
    )
    """The cloud serverless function tags used as resource filter criteria."""


class ResourceFilterCriteriaDict(TypedDict):
    account_id: NotRequired[list[ResourceStringFilterDict]]
    resource_id: NotRequired[list[ResourceStringFilterDict]]
    resource_type: NotRequired[list[ResourceStringFilterDict]]
    ecr_repository_name: NotRequired[list[ResourceStringFilterDict]]
    lambda_function_name: NotRequired[list[ResourceStringFilterDict]]
    ecr_image_tags: NotRequired[list[ResourceStringFilterDict]]
    ec2_instance_tags: NotRequired[list[ResourceMapFilterDict]]
    lambda_function_tags: NotRequired[list[ResourceMapFilterDict]]
    cloud_provider: NotRequired[list[ResourceStringFilterDict]]
    cloud_provider_account_id: NotRequired[list[ResourceStringFilterDict]]
    cloud_provider_org_id: NotRequired[list[ResourceStringFilterDict]]
    cloud_provider_region: NotRequired[list[ResourceStringFilterDict]]
    cloud_vm_instance_tags: NotRequired[list[ResourceMapFilterDict]]
    cloud_container_image_tags: NotRequired[list[ResourceStringFilterDict]]
    cloud_container_repository_name: NotRequired[list[ResourceStringFilterDict]]
    cloud_container_registry_name: NotRequired[list[ResourceStringFilterDict]]
    cloud_serverless_function_name: NotRequired[list[ResourceStringFilterDict]]
    cloud_serverless_function_runtime: NotRequired[list[ResourceStringFilterDict]]
    cloud_serverless_function_tags: NotRequired[list[ResourceMapFilterDict]]
