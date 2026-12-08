from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accountpermissions import AsyncAccountpermissions
from .apis.assessment_run_api import AsyncAssessmentRunApi
from .apis.assessment_target_api import AsyncAssessmentTargetApi
from .apis.assessment_template_api import AsyncAssessmentTemplateApi
from .apis.cis import AsyncCis
from .apis.cissession import AsyncCissession
from .apis.codesecurity import AsyncCodesecurity
from .apis.codesnippet import AsyncCodesnippet
from .apis.configuration import AsyncConfiguration
from .apis.connector_api import AsyncConnectorApi
from .apis.coverage import AsyncCoverage
from .apis.delegatedadminaccounts import AsyncDelegatedadminaccounts
from .apis.disable import AsyncDisable
from .apis.ec2_deepinspectionconfiguration import AsyncEc2Deepinspectionconfiguration
from .apis.ec2_deepinspectionstatus import AsyncEc2Deepinspectionstatus
from .apis.enable import AsyncEnable
from .apis.encryptionkey import AsyncEncryptionkey
from .apis.filters import AsyncFilters
from .apis.findings import AsyncFindings
from .apis.freetrialinfo_api import AsyncFreetrialinfoApi
from .apis.members import AsyncMembers
from .apis.ondemand import AsyncOndemand
from .apis.operations import AsyncOperations
from .apis.organization_configuration import AsyncOrganizationConfiguration
from .apis.reporting import AsyncReporting
from .apis.sbomexport import AsyncSbomexport
from .apis.scanning import AsyncScanning
from .apis.status_api import AsyncStatusApi
from .apis.tags import AsyncTags
from .apis.usage_api import AsyncUsageApi
from .apis.vulnerabilities import AsyncVulnerabilities
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonInspectorClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonInspectorClient(BaseAmazonInspectorClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def accountpermissions(self) -> AsyncAccountpermissions:
        return AsyncAccountpermissions(self._raw_client, self._server, self._auth)

    @cached_property
    def assessment_run_api(self) -> AsyncAssessmentRunApi:
        return AsyncAssessmentRunApi(self._raw_client, self._server, self._auth)

    @cached_property
    def assessment_target_api(self) -> AsyncAssessmentTargetApi:
        return AsyncAssessmentTargetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def assessment_template_api(self) -> AsyncAssessmentTemplateApi:
        return AsyncAssessmentTemplateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def cis(self) -> AsyncCis:
        return AsyncCis(self._raw_client, self._server, self._auth)

    @cached_property
    def cissession(self) -> AsyncCissession:
        return AsyncCissession(self._raw_client, self._server, self._auth)

    @cached_property
    def codesecurity(self) -> AsyncCodesecurity:
        return AsyncCodesecurity(self._raw_client, self._server, self._auth)

    @cached_property
    def codesnippet(self) -> AsyncCodesnippet:
        return AsyncCodesnippet(self._raw_client, self._server, self._auth)

    @cached_property
    def configuration(self) -> AsyncConfiguration:
        return AsyncConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def connector_api(self) -> AsyncConnectorApi:
        return AsyncConnectorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def coverage(self) -> AsyncCoverage:
        return AsyncCoverage(self._raw_client, self._server, self._auth)

    @cached_property
    def delegatedadminaccounts(self) -> AsyncDelegatedadminaccounts:
        return AsyncDelegatedadminaccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def disable(self) -> AsyncDisable:
        return AsyncDisable(self._raw_client, self._server, self._auth)

    @cached_property
    def ec2_deepinspectionconfiguration(self) -> AsyncEc2Deepinspectionconfiguration:
        return AsyncEc2Deepinspectionconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def ec2_deepinspectionstatus(self) -> AsyncEc2Deepinspectionstatus:
        return AsyncEc2Deepinspectionstatus(self._raw_client, self._server, self._auth)

    @cached_property
    def enable(self) -> AsyncEnable:
        return AsyncEnable(self._raw_client, self._server, self._auth)

    @cached_property
    def encryptionkey(self) -> AsyncEncryptionkey:
        return AsyncEncryptionkey(self._raw_client, self._server, self._auth)

    @cached_property
    def filters(self) -> AsyncFilters:
        return AsyncFilters(self._raw_client, self._server, self._auth)

    @cached_property
    def findings(self) -> AsyncFindings:
        return AsyncFindings(self._raw_client, self._server, self._auth)

    @cached_property
    def freetrialinfo_api(self) -> AsyncFreetrialinfoApi:
        return AsyncFreetrialinfoApi(self._raw_client, self._server, self._auth)

    @cached_property
    def members(self) -> AsyncMembers:
        return AsyncMembers(self._raw_client, self._server, self._auth)

    @cached_property
    def ondemand(self) -> AsyncOndemand:
        return AsyncOndemand(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def organization_configuration(self) -> AsyncOrganizationConfiguration:
        return AsyncOrganizationConfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def reporting(self) -> AsyncReporting:
        return AsyncReporting(self._raw_client, self._server, self._auth)

    @cached_property
    def sbomexport(self) -> AsyncSbomexport:
        return AsyncSbomexport(self._raw_client, self._server, self._auth)

    @cached_property
    def scanning(self) -> AsyncScanning:
        return AsyncScanning(self._raw_client, self._server, self._auth)

    @cached_property
    def status_api(self) -> AsyncStatusApi:
        return AsyncStatusApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def usage_api(self) -> AsyncUsageApi:
        return AsyncUsageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def vulnerabilities(self) -> AsyncVulnerabilities:
        return AsyncVulnerabilities(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonInspectorClient
