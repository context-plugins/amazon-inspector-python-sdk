from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_ec2_instance_details import AwsEc2InstanceDetails, AwsEc2InstanceDetailsDict
from .aws_ecr_container_image_details import AwsEcrContainerImageDetails, AwsEcrContainerImageDetailsDict
from .aws_lambda_function_details import AwsLambdaFunctionDetails, AwsLambdaFunctionDetailsDict
from .code_repository_details import CodeRepositoryDetails, CodeRepositoryDetailsDict
from .image import Image, ImageDict
from .machine_image_details import MachineImageDetails, MachineImageDetailsDict
from .serverless_function import ServerlessFunction, ServerlessFunctionDict
from .vm import Vm, VmDict


class ResourceDetails(SdkBaseModel):
    aws_ec2_instance: Optional[AwsEc2InstanceDetails] = Field(default=UNSET, alias="awsEc2Instance")
    aws_ecr_container_image: Optional[AwsEcrContainerImageDetails] = Field(default=UNSET, alias="awsEcrContainerImage")
    aws_lambda_function: Optional[AwsLambdaFunctionDetails] = Field(default=UNSET, alias="awsLambdaFunction")
    code_repository: Optional[CodeRepositoryDetails] = Field(default=UNSET, alias="codeRepository")
    machine_image: Optional[MachineImageDetails] = Field(default=UNSET, alias="machineImage")
    vm: Optional[Vm] = UNSET
    image: Optional[Image] = UNSET
    serverless_function: Optional[ServerlessFunction] = Field(default=UNSET, alias="serverlessFunction")


class ResourceDetailsDict(TypedDict):
    aws_ec2_instance: NotRequired[AwsEc2InstanceDetailsDict]
    aws_ecr_container_image: NotRequired[AwsEcrContainerImageDetailsDict]
    aws_lambda_function: NotRequired[AwsLambdaFunctionDetailsDict]
    code_repository: NotRequired[CodeRepositoryDetailsDict]
    machine_image: NotRequired[MachineImageDetailsDict]
    vm: NotRequired[VmDict]
    image: NotRequired[ImageDict]
    serverless_function: NotRequired[ServerlessFunctionDict]
