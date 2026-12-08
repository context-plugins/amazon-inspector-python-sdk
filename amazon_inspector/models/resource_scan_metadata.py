from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_repository_metadata import CodeRepositoryMetadata, CodeRepositoryMetadataDict
from .container_image_metadata import ContainerImageMetadata, ContainerImageMetadataDict
from .container_registry_metadata import ContainerRegistryMetadata, ContainerRegistryMetadataDict
from .container_repository_metadata import ContainerRepositoryMetadata, ContainerRepositoryMetadataDict
from .ec2_metadata import Ec2Metadata, Ec2MetadataDict
from .ecr_container_image_metadata import EcrContainerImageMetadata, EcrContainerImageMetadataDict
from .ecr_repository_metadata import EcrRepositoryMetadata, EcrRepositoryMetadataDict
from .lambda_function_metadata import LambdaFunctionMetadata, LambdaFunctionMetadataDict
from .machine_image_metadata import MachineImageMetadata, MachineImageMetadataDict
from .serverless_function_metadata import ServerlessFunctionMetadata, ServerlessFunctionMetadataDict
from .vm_instance_metadata import VmInstanceMetadata, VmInstanceMetadataDict


class ResourceScanMetadata(SdkBaseModel):
    ecr_repository: Optional[EcrRepositoryMetadata] = Field(default=UNSET, alias="ecrRepository")
    ecr_image: Optional[EcrContainerImageMetadata] = Field(default=UNSET, alias="ecrImage")
    ec2: Optional[Ec2Metadata] = UNSET
    lambda_function: Optional[LambdaFunctionMetadata] = Field(default=UNSET, alias="lambdaFunction")
    code_repository: Optional[CodeRepositoryMetadata] = Field(default=UNSET, alias="codeRepository")
    vm_instance: Optional[VmInstanceMetadata] = Field(default=UNSET, alias="vmInstance")
    container_image: Optional[ContainerImageMetadata] = Field(default=UNSET, alias="containerImage")
    container_repository: Optional[ContainerRepositoryMetadata] = Field(default=UNSET, alias="containerRepository")
    container_registry: Optional[ContainerRegistryMetadata] = Field(default=UNSET, alias="containerRegistry")
    serverless_function: Optional[ServerlessFunctionMetadata] = Field(default=UNSET, alias="serverlessFunction")
    machine_image: Optional[MachineImageMetadata] = Field(default=UNSET, alias="machineImage")


class ResourceScanMetadataDict(TypedDict):
    ecr_repository: NotRequired[EcrRepositoryMetadataDict]
    ecr_image: NotRequired[EcrContainerImageMetadataDict]
    ec2: NotRequired[Ec2MetadataDict]
    lambda_function: NotRequired[LambdaFunctionMetadataDict]
    code_repository: NotRequired[CodeRepositoryMetadataDict]
    vm_instance: NotRequired[VmInstanceMetadataDict]
    container_image: NotRequired[ContainerImageMetadataDict]
    container_repository: NotRequired[ContainerRepositoryMetadataDict]
    container_registry: NotRequired[ContainerRegistryMetadataDict]
    serverless_function: NotRequired[ServerlessFunctionMetadataDict]
    machine_image: NotRequired[MachineImageMetadataDict]
