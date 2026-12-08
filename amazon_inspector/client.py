from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accountpermissions import Accountpermissions
from .apis.assessment_run_api import AssessmentRunApi
from .apis.assessment_target_api import AssessmentTargetApi
from .apis.assessment_template_api import AssessmentTemplateApi
from .apis.cis import Cis
from .apis.cissession import Cissession
from .apis.codesecurity import Codesecurity
from .apis.codesnippet import Codesnippet
from .apis.configuration import Configuration
from .apis.connector_api import ConnectorApi
from .apis.coverage import Coverage
from .apis.delegatedadminaccounts import Delegatedadminaccounts
from .apis.disable import Disable
from .apis.ec2_deepinspectionconfiguration import Ec2Deepinspectionconfiguration
from .apis.ec2_deepinspectionstatus import Ec2Deepinspectionstatus
from .apis.enable import Enable
from .apis.encryptionkey import Encryptionkey
from .apis.filters import Filters
from .apis.findings import Findings
from .apis.freetrialinfo_api import FreetrialinfoApi
from .apis.members import Members
from .apis.ondemand import Ondemand
from .apis.operations import Operations
from .apis.organization_configuration import OrganizationConfiguration
from .apis.reporting import Reporting
from .apis.sbomexport import Sbomexport
from .apis.scanning import Scanning
from .apis.status_api import StatusApi
from .apis.tags import Tags
from .apis.usage_api import UsageApi
from .apis.vulnerabilities import Vulnerabilities
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonInspectorClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonInspectorClient(BaseAmazonInspectorClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonInspectorClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_INSPECTOR_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def accountpermissions(self) -> Accountpermissions:
        return Accountpermissions(self._raw_client, self._server, self._auth)

    @cached_property
    def assessment_run_api(self) -> AssessmentRunApi:
        return AssessmentRunApi(self._raw_client, self._server, self._auth)

    @cached_property
    def assessment_target_api(self) -> AssessmentTargetApi:
        return AssessmentTargetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def assessment_template_api(self) -> AssessmentTemplateApi:
        return AssessmentTemplateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cis(self) -> Cis:
        return Cis(self._raw_client, self._server, self._auth)

    @cached_property
    def cissession(self) -> Cissession:
        return Cissession(self._raw_client, self._server, self._auth)

    @cached_property
    def codesecurity(self) -> Codesecurity:
        return Codesecurity(self._raw_client, self._server, self._auth)

    @cached_property
    def codesnippet(self) -> Codesnippet:
        return Codesnippet(self._raw_client, self._server, self._auth)

    @cached_property
    def configuration(self) -> Configuration:
        return Configuration(self._raw_client, self._server, self._auth)

    @cached_property
    def connector_api(self) -> ConnectorApi:
        return ConnectorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def coverage(self) -> Coverage:
        return Coverage(self._raw_client, self._server, self._auth)

    @cached_property
    def delegatedadminaccounts(self) -> Delegatedadminaccounts:
        return Delegatedadminaccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def disable(self) -> Disable:
        return Disable(self._raw_client, self._server, self._auth)

    @cached_property
    def ec2_deepinspectionconfiguration(self) -> Ec2Deepinspectionconfiguration:
        return Ec2Deepinspectionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def ec2_deepinspectionstatus(self) -> Ec2Deepinspectionstatus:
        return Ec2Deepinspectionstatus(self._raw_client, self._server, self._auth)

    @cached_property
    def enable(self) -> Enable:
        return Enable(self._raw_client, self._server, self._auth)

    @cached_property
    def encryptionkey(self) -> Encryptionkey:
        return Encryptionkey(self._raw_client, self._server, self._auth)

    @cached_property
    def filters(self) -> Filters:
        return Filters(self._raw_client, self._server, self._auth)

    @cached_property
    def findings(self) -> Findings:
        return Findings(self._raw_client, self._server, self._auth)

    @cached_property
    def freetrialinfo_api(self) -> FreetrialinfoApi:
        return FreetrialinfoApi(self._raw_client, self._server, self._auth)

    @cached_property
    def members(self) -> Members:
        return Members(self._raw_client, self._server, self._auth)

    @cached_property
    def ondemand(self) -> Ondemand:
        return Ondemand(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def organization_configuration(self) -> OrganizationConfiguration:
        return OrganizationConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def reporting(self) -> Reporting:
        return Reporting(self._raw_client, self._server, self._auth)

    @cached_property
    def sbomexport(self) -> Sbomexport:
        return Sbomexport(self._raw_client, self._server, self._auth)

    @cached_property
    def scanning(self) -> Scanning:
        return Scanning(self._raw_client, self._server, self._auth)

    @cached_property
    def status_api(self) -> StatusApi:
        return StatusApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def usage_api(self) -> UsageApi:
        return UsageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vulnerabilities(self) -> Vulnerabilities:
        return Vulnerabilities(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonInspectorClient
