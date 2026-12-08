from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .code_vulnerability_details import CodeVulnerabilityDetails, CodeVulnerabilityDetailsDict
from .epss_details import EpssDetails, EpssDetailsDict
from .exploitability_details import ExploitabilityDetails, ExploitabilityDetailsDict
from .inspector_score_details import InspectorScoreDetails, InspectorScoreDetailsDict
from .network_reachability_details import NetworkReachabilityDetails, NetworkReachabilityDetailsDict
from .package_vulnerability_details import PackageVulnerabilityDetails, PackageVulnerabilityDetailsDict
from .remediation import Remediation, RemediationDict
from .resource import Resource, ResourceDict


class Finding(SdkBaseModel):
    finding_arn: str = Field(alias="findingArn")
    """The Amazon Resource Number (ARN) of the finding."""

    aws_account_id: str = Field(alias="awsAccountId")
    """The Amazon Web Services account ID associated with the finding."""

    type_: str = Field(alias="type")
    """The type of the finding. The type value determines the valid values for resource in your request. For more
    information, see Finding types in the Amazon Inspector user guide."""

    description: str
    """The description of the finding."""

    title: Optional[str] = UNSET
    """The title of the finding."""

    remediation: Remediation
    severity: str
    """The severity of the finding. UNTRIAGED applies to PACKAGE_VULNERABILITY type findings that the vendor has not
    assigned a severity yet. For more information, see Severity levels for findings in the Amazon Inspector user
    guide."""

    first_observed_at: RFC3339DateTime = Field(alias="firstObservedAt")
    """The date and time that the finding was first observed."""

    last_observed_at: RFC3339DateTime = Field(alias="lastObservedAt")
    """The date and time the finding was last observed. This timestamp for this field remains unchanged until a finding
    is updated."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the finding was last updated at."""

    status: str
    """The status of the finding."""

    resources: list[Resource]
    """Contains information on the resources involved in a finding. The resource value determines the valid values for
    type in your request. For more information, see Finding types in the Amazon Inspector user guide."""

    inspector_score: Optional[float] = Field(default=UNSET, alias="inspectorScore")
    """The Amazon Inspector score given to the finding."""

    inspector_score_details: Optional[InspectorScoreDetails] = Field(default=UNSET, alias="inspectorScoreDetails")
    network_reachability_details: Optional[NetworkReachabilityDetails] = Field(
        default=UNSET, alias="networkReachabilityDetails"
    )
    package_vulnerability_details: Optional[PackageVulnerabilityDetails] = Field(
        default=UNSET, alias="packageVulnerabilityDetails"
    )
    fix_available: Optional[str] = Field(default=UNSET, alias="fixAvailable")
    """Details on whether a fix is available through a version update. This value can be YES, NO, or PARTIAL. A PARTIAL
    fix means that some, but not all, of the packages identified in the finding have fixes available through updated
    versions."""

    exploit_available: Optional[str] = Field(default=UNSET, alias="exploitAvailable")
    """If a finding discovered in your environment has an exploit available."""

    exploitability_details: Optional[ExploitabilityDetails] = Field(default=UNSET, alias="exploitabilityDetails")
    code_vulnerability_details: Optional[CodeVulnerabilityDetails] = Field(
        default=UNSET, alias="codeVulnerabilityDetails"
    )
    epss: Optional[EpssDetails] = UNSET


class FindingDict(TypedDict):
    finding_arn: str
    aws_account_id: str
    type_: str
    description: str
    title: NotRequired[str]
    remediation: RemediationDict
    severity: str
    first_observed_at: RFC3339DateTime
    last_observed_at: RFC3339DateTime
    updated_at: NotRequired[RFC3339DateTime]
    status: str
    resources: list[ResourceDict]
    inspector_score: NotRequired[float]
    inspector_score_details: NotRequired[InspectorScoreDetailsDict]
    network_reachability_details: NotRequired[NetworkReachabilityDetailsDict]
    package_vulnerability_details: NotRequired[PackageVulnerabilityDetailsDict]
    fix_available: NotRequired[str]
    exploit_available: NotRequired[str]
    exploitability_details: NotRequired[ExploitabilityDetailsDict]
    code_vulnerability_details: NotRequired[CodeVulnerabilityDetailsDict]
    epss: NotRequired[EpssDetailsDict]
