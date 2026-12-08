from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_aggregation import AccountAggregation, AccountAggregationDict
from .ami_aggregation import AmiAggregation, AmiAggregationDict
from .aws_ecr_container_aggregation import AwsEcrContainerAggregation, AwsEcrContainerAggregationDict
from .code_repository_aggregation import CodeRepositoryAggregation, CodeRepositoryAggregationDict
from .container_image_aggregation import ContainerImageAggregation, ContainerImageAggregationDict
from .ec2_instance_aggregation import Ec2InstanceAggregation, Ec2InstanceAggregationDict
from .finding_type_aggregation import FindingTypeAggregation, FindingTypeAggregationDict
from .image_layer_aggregation import ImageLayerAggregation, ImageLayerAggregationDict
from .lambda_function_aggregation import LambdaFunctionAggregation, LambdaFunctionAggregationDict
from .lambda_layer_aggregation import LambdaLayerAggregation, LambdaLayerAggregationDict
from .package_aggregation import PackageAggregation, PackageAggregationDict
from .repository_aggregation import RepositoryAggregation, RepositoryAggregationDict
from .serverless_function_aggregation import ServerlessFunctionAggregation, ServerlessFunctionAggregationDict
from .title_aggregation import TitleAggregation, TitleAggregationDict
from .vm_instance_aggregation import VmInstanceAggregation, VmInstanceAggregationDict


class AggregationRequest(SdkBaseModel):
    """Exactly one member is set."""

    account_aggregation: Optional[AccountAggregation] = Field(default=UNSET, alias="accountAggregation")
    ami_aggregation: Optional[AmiAggregation] = Field(default=UNSET, alias="amiAggregation")
    aws_ecr_container_aggregation: Optional[AwsEcrContainerAggregation] = Field(
        default=UNSET, alias="awsEcrContainerAggregation"
    )
    ec2_instance_aggregation: Optional[Ec2InstanceAggregation] = Field(default=UNSET, alias="ec2InstanceAggregation")
    finding_type_aggregation: Optional[FindingTypeAggregation] = Field(default=UNSET, alias="findingTypeAggregation")
    image_layer_aggregation: Optional[ImageLayerAggregation] = Field(default=UNSET, alias="imageLayerAggregation")
    package_aggregation: Optional[PackageAggregation] = Field(default=UNSET, alias="packageAggregation")
    repository_aggregation: Optional[RepositoryAggregation] = Field(default=UNSET, alias="repositoryAggregation")
    title_aggregation: Optional[TitleAggregation] = Field(default=UNSET, alias="titleAggregation")
    lambda_layer_aggregation: Optional[LambdaLayerAggregation] = Field(default=UNSET, alias="lambdaLayerAggregation")
    lambda_function_aggregation: Optional[LambdaFunctionAggregation] = Field(
        default=UNSET, alias="lambdaFunctionAggregation"
    )
    code_repository_aggregation: Optional[CodeRepositoryAggregation] = Field(
        default=UNSET, alias="codeRepositoryAggregation"
    )
    vm_instance_aggregation: Optional[VmInstanceAggregation] = Field(default=UNSET, alias="vmInstanceAggregation")
    container_image_aggregation: Optional[ContainerImageAggregation] = Field(
        default=UNSET, alias="containerImageAggregation"
    )
    serverless_function_aggregation: Optional[ServerlessFunctionAggregation] = Field(
        default=UNSET, alias="serverlessFunctionAggregation"
    )


class AggregationRequestDict(TypedDict):
    account_aggregation: NotRequired[AccountAggregationDict]
    ami_aggregation: NotRequired[AmiAggregationDict]
    aws_ecr_container_aggregation: NotRequired[AwsEcrContainerAggregationDict]
    ec2_instance_aggregation: NotRequired[Ec2InstanceAggregationDict]
    finding_type_aggregation: NotRequired[FindingTypeAggregationDict]
    image_layer_aggregation: NotRequired[ImageLayerAggregationDict]
    package_aggregation: NotRequired[PackageAggregationDict]
    repository_aggregation: NotRequired[RepositoryAggregationDict]
    title_aggregation: NotRequired[TitleAggregationDict]
    lambda_layer_aggregation: NotRequired[LambdaLayerAggregationDict]
    lambda_function_aggregation: NotRequired[LambdaFunctionAggregationDict]
    code_repository_aggregation: NotRequired[CodeRepositoryAggregationDict]
    vm_instance_aggregation: NotRequired[VmInstanceAggregationDict]
    container_image_aggregation: NotRequired[ContainerImageAggregationDict]
    serverless_function_aggregation: NotRequired[ServerlessFunctionAggregationDict]
