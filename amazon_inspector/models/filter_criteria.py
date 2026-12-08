from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_filter import DateFilter, DateFilterDict
from .map_filter import MapFilter, MapFilterDict
from .number_filter import NumberFilter, NumberFilterDict
from .package_filter import PackageFilter, PackageFilterDict
from .port_range_filter import PortRangeFilter, PortRangeFilterDict
from .string_filter import StringFilter, StringFilterDict


class FilterCriteria(SdkBaseModel):
    finding_arn: Optional[list[StringFilter]] = Field(default=UNSET, alias="findingArn")
    """Details on the finding ARNs used to filter findings."""

    aws_account_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="awsAccountId")
    """Details of the Amazon Web Services account IDs used to filter findings."""

    finding_type: Optional[list[StringFilter]] = Field(default=UNSET, alias="findingType")
    """Details on the finding types used to filter findings."""

    severity: Optional[list[StringFilter]] = UNSET
    """Details on the severity used to filter findings."""

    first_observed_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="firstObservedAt")
    """Details on the date and time a finding was first seen used to filter findings."""

    last_observed_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="lastObservedAt")
    """Details on the date and time a finding was last seen used to filter findings."""

    updated_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="updatedAt")
    """Details on the date and time a finding was last updated at used to filter findings."""

    finding_status: Optional[list[StringFilter]] = Field(default=UNSET, alias="findingStatus")
    """Details on the finding status types used to filter findings."""

    title: Optional[list[StringFilter]] = UNSET
    """Details on the finding title used to filter findings."""

    inspector_score: Optional[list[NumberFilter]] = Field(default=UNSET, alias="inspectorScore")
    """The Amazon Inspector score to filter on."""

    resource_type: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceType")
    """Details on the resource types used to filter findings."""

    resource_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="resourceId")
    """Details on the resource IDs used to filter findings."""

    resource_tags: Optional[list[MapFilter]] = Field(default=UNSET, alias="resourceTags")
    """Details on the resource tags used to filter findings."""

    ec2_instance_image_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="ec2InstanceImageId")
    """Details of the Amazon EC2 instance image IDs used to filter findings."""

    ec2_instance_vpc_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="ec2InstanceVpcId")
    """Details of the Amazon EC2 instance VPC IDs used to filter findings."""

    ec2_instance_subnet_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="ec2InstanceSubnetId")
    """Details of the Amazon EC2 instance subnet IDs used to filter findings."""

    ecr_image_pushed_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="ecrImagePushedAt")
    """Details on the Amazon ECR image push date and time used to filter findings."""

    ecr_image_architecture: Optional[list[StringFilter]] = Field(default=UNSET, alias="ecrImageArchitecture")
    """Details of the Amazon ECR image architecture types used to filter findings."""

    ecr_image_registry: Optional[list[StringFilter]] = Field(default=UNSET, alias="ecrImageRegistry")
    """Details on the Amazon ECR registry used to filter findings."""

    ecr_image_repository_name: Optional[list[StringFilter]] = Field(default=UNSET, alias="ecrImageRepositoryName")
    """Details on the name of the Amazon ECR repository used to filter findings."""

    ecr_image_tags: Optional[list[StringFilter]] = Field(default=UNSET, alias="ecrImageTags")
    """The tags attached to the Amazon ECR container image."""

    ecr_image_hash: Optional[list[StringFilter]] = Field(default=UNSET, alias="ecrImageHash")
    """Details of the Amazon ECR image hashes used to filter findings."""

    ecr_image_last_in_use_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="ecrImageLastInUseAt")
    """Filter criteria indicating when an Amazon ECR image was last used in an Amazon ECS cluster task or Amazon EKS
    cluster pod."""

    ecr_image_in_use_count: Optional[list[NumberFilter]] = Field(default=UNSET, alias="ecrImageInUseCount")
    """Filter criteria indicating when details for an Amazon ECR image include when an Amazon ECR image is in use."""

    port_range: Optional[list[PortRangeFilter]] = Field(default=UNSET, alias="portRange")
    """Details on the port ranges used to filter findings."""

    network_protocol: Optional[list[StringFilter]] = Field(default=UNSET, alias="networkProtocol")
    """Details on network protocol used to filter findings."""

    component_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="componentId")
    """Details of the component IDs used to filter findings."""

    component_type: Optional[list[StringFilter]] = Field(default=UNSET, alias="componentType")
    """Details of the component types used to filter findings."""

    vulnerability_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="vulnerabilityId")
    """Details on the vulnerability ID used to filter findings."""

    vulnerability_source: Optional[list[StringFilter]] = Field(default=UNSET, alias="vulnerabilitySource")
    """Details on the vulnerability type used to filter findings."""

    vendor_severity: Optional[list[StringFilter]] = Field(default=UNSET, alias="vendorSeverity")
    """Details on the vendor severity used to filter findings."""

    vulnerable_packages: Optional[list[PackageFilter]] = Field(default=UNSET, alias="vulnerablePackages")
    """Details on the vulnerable packages used to filter findings."""

    related_vulnerabilities: Optional[list[StringFilter]] = Field(default=UNSET, alias="relatedVulnerabilities")
    """Details on the related vulnerabilities used to filter findings."""

    fix_available: Optional[list[StringFilter]] = Field(default=UNSET, alias="fixAvailable")
    """Details on whether a fix is available through a version update. This value can be YES, NO, or PARTIAL. A PARTIAL
    fix means that some, but not all, of the packages identified in the finding have fixes available through updated
    versions."""

    lambda_function_name: Optional[list[StringFilter]] = Field(default=UNSET, alias="lambdaFunctionName")
    """Filters the list of Amazon Web Services Lambda functions by the name of the function."""

    lambda_function_layers: Optional[list[StringFilter]] = Field(default=UNSET, alias="lambdaFunctionLayers")
    """Filters the list of Amazon Web Services Lambda functions by the function's layers. A Lambda function can have up
    to five layers."""

    lambda_function_runtime: Optional[list[StringFilter]] = Field(default=UNSET, alias="lambdaFunctionRuntime")
    """Filters the list of Amazon Web Services Lambda functions by the runtime environment for the Lambda function."""

    lambda_function_last_modified_at: Optional[list[DateFilter]] = Field(
        default=UNSET, alias="lambdaFunctionLastModifiedAt"
    )
    """Filters the list of Amazon Web Services Lambda functions by the date and time that a user last updated the
    configuration, in ISO 8601 format"""

    lambda_function_execution_role_arn: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="lambdaFunctionExecutionRoleArn"
    )
    """Filters the list of Amazon Web Services Lambda functions by execution role."""

    exploit_available: Optional[list[StringFilter]] = Field(default=UNSET, alias="exploitAvailable")
    """Filters the list of Amazon Web Services Lambda findings by the availability of exploits."""

    code_vulnerability_detector_name: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="codeVulnerabilityDetectorName"
    )
    """The name of the detector used to identify a code vulnerability in a Lambda function used to filter findings."""

    code_vulnerability_detector_tags: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="codeVulnerabilityDetectorTags"
    )
    """The detector type tag associated with the vulnerability used to filter findings. Detector tags group related
    vulnerabilities by common themes or tactics. For a list of available tags by programming language, see Java tags, or
    Python tags."""

    code_vulnerability_file_path: Optional[list[StringFilter]] = Field(default=UNSET, alias="codeVulnerabilityFilePath")
    """The file path to the file in a Lambda function that contains a code vulnerability used to filter findings."""

    epss_score: Optional[list[NumberFilter]] = Field(default=UNSET, alias="epssScore")
    """The EPSS score used to filter findings."""

    code_repository_project_name: Optional[list[StringFilter]] = Field(default=UNSET, alias="codeRepositoryProjectName")
    """Filter criteria for findings based on the project name in a code repository."""

    code_repository_provider_type: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="codeRepositoryProviderType"
    )
    """Filter criteria for findings based on the repository provider type (such as GitHub, GitLab, etc.)."""

    machine_image_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="machineImageId")
    """The ID of the Amazon Machine Image (AMI) used to filter findings."""

    machine_image_name: Optional[list[StringFilter]] = Field(default=UNSET, alias="machineImageName")
    """The name of the Amazon Machine Image (AMI) used to filter findings."""

    machine_image_owner_account_id: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="machineImageOwnerAccountId"
    )
    """The ID of the Amazon Web Services account that owns the Amazon Machine Image (AMI) used to filter findings."""

    machine_image_platform: Optional[list[StringFilter]] = Field(default=UNSET, alias="machineImagePlatform")
    """The platform of the Amazon Machine Image (AMI) used to filter findings."""

    cloud_provider: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudProvider")
    """Filter criteria for the cloud provider."""

    cloud_provider_region: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudProviderRegion")
    """Filter criteria for the cloud provider region."""

    cloud_provider_account_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudProviderAccountId")
    """Filter criteria for the cloud provider account ID."""

    cloud_provider_org_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudProviderOrgId")
    """Filter criteria for the cloud provider organization ID."""

    cloud_vm_image_reference: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudVmImageReference")
    """Filter criteria for the image reference of a VM instance."""

    cloud_vm_network_id: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudVmNetworkId")
    """Filter criteria for the network ID of a VM instance."""

    cloud_vm_subnet_ids: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudVmSubnetIds")
    """Filter criteria for the subnet IDs of a VM instance."""

    cloud_image_repository_name: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudImageRepositoryName")
    """Filter criteria for the repository name of a container image."""

    cloud_image_registry: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudImageRegistry")
    """Filter criteria for the registry of a container image."""

    cloud_image_digest: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudImageDigest")
    """Filter criteria for the digest of a container image."""

    cloud_image_tags: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudImageTags")
    """Filter criteria for the tags of a container image."""

    cloud_image_pushed_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="cloudImagePushedAt")
    """Filter criteria for when a container image was pushed."""

    cloud_image_architecture: Optional[list[StringFilter]] = Field(default=UNSET, alias="cloudImageArchitecture")
    """Filter criteria for the architecture of a container image."""

    cloud_image_last_in_use_at: Optional[list[DateFilter]] = Field(default=UNSET, alias="cloudImageLastInUseAt")
    """Filter criteria for the last time a container image was in use."""

    cloud_image_in_use_count: Optional[list[NumberFilter]] = Field(default=UNSET, alias="cloudImageInUseCount")
    """Filter criteria for the in-use count of a container image."""

    cloud_serverless_function_name: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionName"
    )
    """Filter criteria for the name of a serverless function."""

    cloud_serverless_function_runtime: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionRuntime"
    )
    """Filter criteria for the runtime of a serverless function."""

    cloud_serverless_function_last_modified_at: Optional[list[DateFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionLastModifiedAt"
    )
    """Filter criteria for when a serverless function was last modified."""

    cloud_serverless_function_execution_role: Optional[list[StringFilter]] = Field(
        default=UNSET, alias="cloudServerlessFunctionExecutionRole"
    )
    """Filter criteria for the execution role of a serverless function."""


class FilterCriteriaDict(TypedDict):
    finding_arn: NotRequired[list[StringFilterDict]]
    aws_account_id: NotRequired[list[StringFilterDict]]
    finding_type: NotRequired[list[StringFilterDict]]
    severity: NotRequired[list[StringFilterDict]]
    first_observed_at: NotRequired[list[DateFilterDict]]
    last_observed_at: NotRequired[list[DateFilterDict]]
    updated_at: NotRequired[list[DateFilterDict]]
    finding_status: NotRequired[list[StringFilterDict]]
    title: NotRequired[list[StringFilterDict]]
    inspector_score: NotRequired[list[NumberFilterDict]]
    resource_type: NotRequired[list[StringFilterDict]]
    resource_id: NotRequired[list[StringFilterDict]]
    resource_tags: NotRequired[list[MapFilterDict]]
    ec2_instance_image_id: NotRequired[list[StringFilterDict]]
    ec2_instance_vpc_id: NotRequired[list[StringFilterDict]]
    ec2_instance_subnet_id: NotRequired[list[StringFilterDict]]
    ecr_image_pushed_at: NotRequired[list[DateFilterDict]]
    ecr_image_architecture: NotRequired[list[StringFilterDict]]
    ecr_image_registry: NotRequired[list[StringFilterDict]]
    ecr_image_repository_name: NotRequired[list[StringFilterDict]]
    ecr_image_tags: NotRequired[list[StringFilterDict]]
    ecr_image_hash: NotRequired[list[StringFilterDict]]
    ecr_image_last_in_use_at: NotRequired[list[DateFilterDict]]
    ecr_image_in_use_count: NotRequired[list[NumberFilterDict]]
    port_range: NotRequired[list[PortRangeFilterDict]]
    network_protocol: NotRequired[list[StringFilterDict]]
    component_id: NotRequired[list[StringFilterDict]]
    component_type: NotRequired[list[StringFilterDict]]
    vulnerability_id: NotRequired[list[StringFilterDict]]
    vulnerability_source: NotRequired[list[StringFilterDict]]
    vendor_severity: NotRequired[list[StringFilterDict]]
    vulnerable_packages: NotRequired[list[PackageFilterDict]]
    related_vulnerabilities: NotRequired[list[StringFilterDict]]
    fix_available: NotRequired[list[StringFilterDict]]
    lambda_function_name: NotRequired[list[StringFilterDict]]
    lambda_function_layers: NotRequired[list[StringFilterDict]]
    lambda_function_runtime: NotRequired[list[StringFilterDict]]
    lambda_function_last_modified_at: NotRequired[list[DateFilterDict]]
    lambda_function_execution_role_arn: NotRequired[list[StringFilterDict]]
    exploit_available: NotRequired[list[StringFilterDict]]
    code_vulnerability_detector_name: NotRequired[list[StringFilterDict]]
    code_vulnerability_detector_tags: NotRequired[list[StringFilterDict]]
    code_vulnerability_file_path: NotRequired[list[StringFilterDict]]
    epss_score: NotRequired[list[NumberFilterDict]]
    code_repository_project_name: NotRequired[list[StringFilterDict]]
    code_repository_provider_type: NotRequired[list[StringFilterDict]]
    machine_image_id: NotRequired[list[StringFilterDict]]
    machine_image_name: NotRequired[list[StringFilterDict]]
    machine_image_owner_account_id: NotRequired[list[StringFilterDict]]
    machine_image_platform: NotRequired[list[StringFilterDict]]
    cloud_provider: NotRequired[list[StringFilterDict]]
    cloud_provider_region: NotRequired[list[StringFilterDict]]
    cloud_provider_account_id: NotRequired[list[StringFilterDict]]
    cloud_provider_org_id: NotRequired[list[StringFilterDict]]
    cloud_vm_image_reference: NotRequired[list[StringFilterDict]]
    cloud_vm_network_id: NotRequired[list[StringFilterDict]]
    cloud_vm_subnet_ids: NotRequired[list[StringFilterDict]]
    cloud_image_repository_name: NotRequired[list[StringFilterDict]]
    cloud_image_registry: NotRequired[list[StringFilterDict]]
    cloud_image_digest: NotRequired[list[StringFilterDict]]
    cloud_image_tags: NotRequired[list[StringFilterDict]]
    cloud_image_pushed_at: NotRequired[list[DateFilterDict]]
    cloud_image_architecture: NotRequired[list[StringFilterDict]]
    cloud_image_last_in_use_at: NotRequired[list[DateFilterDict]]
    cloud_image_in_use_count: NotRequired[list[NumberFilterDict]]
    cloud_serverless_function_name: NotRequired[list[StringFilterDict]]
    cloud_serverless_function_runtime: NotRequired[list[StringFilterDict]]
    cloud_serverless_function_last_modified_at: NotRequired[list[DateFilterDict]]
    cloud_serverless_function_execution_role: NotRequired[list[StringFilterDict]]
