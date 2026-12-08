from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cisa_data import CisaData, CisaDataDict
from .evidence import Evidence, EvidenceDict
from .exploit_observed import ExploitObserved, ExploitObservedDict


class FindingDetail(SdkBaseModel):
    finding_arn: Optional[str] = Field(default=UNSET, alias="findingArn")
    """The finding ARN that the vulnerability details are associated with."""

    cisa_data: Optional[CisaData] = Field(default=UNSET, alias="cisaData")
    risk_score: Optional[int] = Field(default=UNSET, alias="riskScore")
    """The risk score of the vulnerability."""

    evidences: Optional[list[Evidence]] = UNSET
    """Information on the evidence of the vulnerability."""

    ttps: Optional[list[str]] = UNSET
    """The MITRE adversary tactics, techniques, or procedures (TTPs) associated with the vulnerability."""

    tools: Optional[list[str]] = UNSET
    """The known malware tools or kits that can exploit the vulnerability."""

    exploit_observed: Optional[ExploitObserved] = Field(default=UNSET, alias="exploitObserved")
    reference_urls: Optional[list[str]] = Field(default=UNSET, alias="referenceUrls")
    """The reference URLs for the vulnerability data."""

    cwes: Optional[list[str]] = UNSET
    """The Common Weakness Enumerations (CWEs) associated with the vulnerability."""

    epss_score: Optional[float] = Field(default=UNSET, alias="epssScore")
    """The Exploit Prediction Scoring System (EPSS) score of the vulnerability."""


class FindingDetailDict(TypedDict):
    finding_arn: NotRequired[str]
    cisa_data: NotRequired[CisaDataDict]
    risk_score: NotRequired[int]
    evidences: NotRequired[list[EvidenceDict]]
    ttps: NotRequired[list[str]]
    tools: NotRequired[list[str]]
    exploit_observed: NotRequired[ExploitObservedDict]
    reference_urls: NotRequired[list[str]]
    cwes: NotRequired[list[str]]
    epss_score: NotRequired[float]
