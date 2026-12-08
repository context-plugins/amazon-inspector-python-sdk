from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coverage_date_filter import CoverageDateFilter, CoverageDateFilterDict
from .coverage_map_filter import CoverageMapFilter, CoverageMapFilterDict
from .coverage_number_filter import CoverageNumberFilter, CoverageNumberFilterDict
from .coverage_string_filter import CoverageStringFilter, CoverageStringFilterDict


class CoverageFilterCriteria(SdkBaseModel):
    scan_status_code: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="scanStatusCode")
    """The scan status code to filter on. Valid values are: ValidationException, InternalServerException,
    ResourceNotFoundException, BadRequestException, and ThrottlingException."""

    scan_status_reason: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="scanStatusReason")
    """The scan status reason to filter on."""

    account_id: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="accountId")
    """An array of Amazon Web Services account IDs to return coverage statistics for."""

    resource_id: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="resourceId")
    """An array of Amazon Web Services resource IDs to return coverage statistics for."""

    resource_type: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="resourceType")
    """An array of Amazon Web Services resource types to return coverage statistics for. The values can be
    AWS_EC2_INSTANCE, AWS_LAMBDA_FUNCTION, AWS_ECR_CONTAINER_IMAGE, AWS_ECR_REPOSITORY or AWS_ACCOUNT."""

    scan_type: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="scanType")
    """An array of Amazon Inspector scan types to return coverage statistics for."""

    ecr_repository_name: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="ecrRepositoryName")
    """The Amazon ECR repository name to filter on."""

    ecr_image_tags: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="ecrImageTags")
    """The Amazon ECR image tags to filter on."""

    ec2_instance_tags: Optional[list[CoverageMapFilter]] = Field(default=UNSET, alias="ec2InstanceTags")
    """The Amazon EC2 instance tags to filter on."""

    lambda_function_name: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="lambdaFunctionName")
    """Returns coverage statistics for Amazon Web Services Lambda functions filtered by function names."""

    lambda_function_tags: Optional[list[CoverageMapFilter]] = Field(default=UNSET, alias="lambdaFunctionTags")
    """Returns coverage statistics for Amazon Web Services Lambda functions filtered by tag."""

    lambda_function_runtime: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="lambdaFunctionRuntime")
    """Returns coverage statistics for Amazon Web Services Lambda functions filtered by runtime."""

    machine_image_tags: Optional[list[CoverageMapFilter]] = Field(default=UNSET, alias="machineImageTags")
    """The machine image tags to filter coverage results by."""

    last_scanned_at: Optional[list[CoverageDateFilter]] = Field(default=UNSET, alias="lastScannedAt")
    """Filters Amazon Web Services resources based on whether Amazon Inspector has checked them for vulnerabilities
    within the specified time range."""

    scan_mode: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="scanMode")
    """The filter to search for Amazon EC2 instance coverage by scan mode. Valid values are EC2_SSM_AGENT_BASED,
    EC2_AGENTLESS, and EC2_INSPECTOR_AGENT_BASED."""

    image_pulled_at: Optional[list[CoverageDateFilter]] = Field(default=UNSET, alias="imagePulledAt")
    """The date an image was last pulled at."""

    ecr_image_last_in_use_at: Optional[list[CoverageDateFilter]] = Field(default=UNSET, alias="ecrImageLastInUseAt")
    """The Amazon ECR image that was last in use."""

    ecr_image_in_use_count: Optional[list[CoverageNumberFilter]] = Field(default=UNSET, alias="ecrImageInUseCount")
    """The number of Amazon ECR images in use."""

    code_repository_project_name: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="codeRepositoryProjectName"
    )
    """Filter criteria for code repositories based on project name."""

    code_repository_provider_type: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="codeRepositoryProviderType"
    )
    """Filter criteria for code repositories based on provider type (such as GitHub, GitLab, etc.)."""

    code_repository_provider_type_visibility: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="codeRepositoryProviderTypeVisibility"
    )
    """Filter criteria for code repositories based on visibility setting (public or private)."""

    last_scanned_commit_id: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="lastScannedCommitId")
    """Filter criteria for code repositories based on the ID of the last scanned commit."""

    cloud_provider: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="cloudProvider")
    """The cloud provider to filter coverage results by."""

    cloud_provider_account_id: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="cloudProviderAccountId"
    )
    """The cloud provider account ID to filter coverage results by."""

    cloud_provider_region: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="cloudProviderRegion")
    """The cloud provider region to filter coverage results by."""

    cloud_vm_instance_tags: Optional[list[CoverageMapFilter]] = Field(default=UNSET, alias="cloudVmInstanceTags")
    """The cloud VM instance tags to filter coverage results by."""

    cloud_container_image_tags: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="cloudContainerImageTags"
    )
    """The cloud container image tags to filter coverage results by."""

    cloud_container_repository_name: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="cloudContainerRepositoryName"
    )
    """The cloud container repository name to filter coverage results by."""

    cloud_container_registry_name: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="cloudContainerRegistryName"
    )
    """The cloud container registry name to filter coverage results by."""

    cloud_serverless_function_name: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionName"
    )
    """The cloud serverless function name to filter coverage results by."""

    cloud_serverless_function_runtime: Optional[list[CoverageStringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionRuntime"
    )
    """The cloud serverless function runtime to filter coverage results by."""

    cloud_serverless_function_tags: Optional[list[CoverageMapFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionTags"
    )
    """The cloud serverless function tags to filter coverage results by."""

    cloud_provider_org_id: Optional[list[CoverageStringFilter]] = Field(default=UNSET, alias="cloudProviderOrgId")
    """The cloud provider organization ID to filter coverage results by."""


class CoverageFilterCriteriaDict(TypedDict):
    scan_status_code: NotRequired[list[CoverageStringFilterDict]]
    scan_status_reason: NotRequired[list[CoverageStringFilterDict]]
    account_id: NotRequired[list[CoverageStringFilterDict]]
    resource_id: NotRequired[list[CoverageStringFilterDict]]
    resource_type: NotRequired[list[CoverageStringFilterDict]]
    scan_type: NotRequired[list[CoverageStringFilterDict]]
    ecr_repository_name: NotRequired[list[CoverageStringFilterDict]]
    ecr_image_tags: NotRequired[list[CoverageStringFilterDict]]
    ec2_instance_tags: NotRequired[list[CoverageMapFilterDict]]
    lambda_function_name: NotRequired[list[CoverageStringFilterDict]]
    lambda_function_tags: NotRequired[list[CoverageMapFilterDict]]
    lambda_function_runtime: NotRequired[list[CoverageStringFilterDict]]
    machine_image_tags: NotRequired[list[CoverageMapFilterDict]]
    last_scanned_at: NotRequired[list[CoverageDateFilterDict]]
    scan_mode: NotRequired[list[CoverageStringFilterDict]]
    image_pulled_at: NotRequired[list[CoverageDateFilterDict]]
    ecr_image_last_in_use_at: NotRequired[list[CoverageDateFilterDict]]
    ecr_image_in_use_count: NotRequired[list[CoverageNumberFilterDict]]
    code_repository_project_name: NotRequired[list[CoverageStringFilterDict]]
    code_repository_provider_type: NotRequired[list[CoverageStringFilterDict]]
    code_repository_provider_type_visibility: NotRequired[list[CoverageStringFilterDict]]
    last_scanned_commit_id: NotRequired[list[CoverageStringFilterDict]]
    cloud_provider: NotRequired[list[CoverageStringFilterDict]]
    cloud_provider_account_id: NotRequired[list[CoverageStringFilterDict]]
    cloud_provider_region: NotRequired[list[CoverageStringFilterDict]]
    cloud_vm_instance_tags: NotRequired[list[CoverageMapFilterDict]]
    cloud_container_image_tags: NotRequired[list[CoverageStringFilterDict]]
    cloud_container_repository_name: NotRequired[list[CoverageStringFilterDict]]
    cloud_container_registry_name: NotRequired[list[CoverageStringFilterDict]]
    cloud_serverless_function_name: NotRequired[list[CoverageStringFilterDict]]
    cloud_serverless_function_runtime: NotRequired[list[CoverageStringFilterDict]]
    cloud_serverless_function_tags: NotRequired[list[CoverageMapFilterDict]]
    cloud_provider_org_id: NotRequired[list[CoverageStringFilterDict]]
