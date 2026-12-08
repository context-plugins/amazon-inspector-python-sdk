from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.send_cis_session_health_error import SendCisSessionHealthErrorBody, send_cis_session_health_error_mapper
from ..errors.send_cis_session_telemetry_error import (
    SendCisSessionTelemetryErrorBody,
    send_cis_session_telemetry_error_mapper,
)
from ..errors.start_cis_session_error import StartCisSessionErrorBody, start_cis_session_error_mapper
from ..errors.stop_cis_session_error import StopCisSessionErrorBody, stop_cis_session_error_mapper
from ..models.cissession_health_send_request import CissessionHealthSendRequest, CissessionHealthSendRequestDict
from ..models.cissession_start_request import CissessionStartRequest, CissessionStartRequestDict
from ..models.cissession_stop_request import CissessionStopRequest, CissessionStopRequestDict
from ..models.cissession_telemetry_send_request import (
    CissessionTelemetrySendRequest,
    CissessionTelemetrySendRequestDict,
)
from ..server.server import Server


class Cissession:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CissessionWithRawResponse(client, server, auth)

    def send_cis_session_health(
        self,
        *,
        body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends a CIS session health. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.send_cis_session_health(body=body, request_options=request_options))

    def send_cis_session_telemetry(
        self,
        *,
        body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends a CIS session telemetry. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.send_cis_session_telemetry(body=body, request_options=request_options))

    def start_cis_session(
        self,
        *,
        body: CissessionStartRequest | CissessionStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_cis_session(body=body, request_options=request_options))

    def stop_cis_session(
        self,
        *,
        body: CissessionStopRequest | CissessionStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to stop a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_cis_session(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CissessionWithRawResponse:
        return self._with_raw_response


class AsyncCissession:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCissessionWithRawResponse(client, server, auth)

    async def send_cis_session_health(
        self,
        *,
        body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends a CIS session health. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.send_cis_session_health(body=body, request_options=request_options))

    async def send_cis_session_telemetry(
        self,
        *,
        body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sends a CIS session telemetry. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_cis_session_telemetry(body=body, request_options=request_options)
        )

    async def start_cis_session(
        self,
        *,
        body: CissessionStartRequest | CissessionStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_cis_session(body=body, request_options=request_options))

    async def stop_cis_session(
        self,
        *,
        body: CissessionStopRequest | CissessionStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to stop a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.stop_cis_session(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCissessionWithRawResponse:
        return self._with_raw_response


class CissessionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def send_cis_session_health(
        self,
        *,
        body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendCisSessionHealthErrorBody]:
        """Sends a CIS session health. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/health/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionHealthSendRequest | CissessionHealthSendRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=send_cis_session_health_error_mapper,
            request_options=request_options,
        )

    def send_cis_session_telemetry(
        self,
        *,
        body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendCisSessionTelemetryErrorBody]:
        """Sends a CIS session telemetry. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/telemetry/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=send_cis_session_telemetry_error_mapper,
            request_options=request_options,
        )

    def start_cis_session(
        self,
        *,
        body: CissessionStartRequest | CissessionStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartCisSessionErrorBody]:
        """Starts a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/start"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionStartRequest | CissessionStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_cis_session_error_mapper,
            request_options=request_options,
        )

    def stop_cis_session(
        self,
        *,
        body: CissessionStopRequest | CissessionStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopCisSessionErrorBody]:
        """Stops a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to stop a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/stop"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionStopRequest | CissessionStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_cis_session_error_mapper,
            request_options=request_options,
        )


class AsyncCissessionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def send_cis_session_health(
        self,
        *,
        body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendCisSessionHealthErrorBody]:
        """Sends a CIS session health. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/health/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionHealthSendRequest | CissessionHealthSendRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=send_cis_session_health_error_mapper,
            request_options=request_options,
        )

    async def send_cis_session_telemetry(
        self,
        *,
        body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendCisSessionTelemetryErrorBody]:
        """Sends a CIS session telemetry. This API is used by the Amazon Inspector SSM plugin to communicate with the
        Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the
        scan ID supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/telemetry/send"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=send_cis_session_telemetry_error_mapper,
            request_options=request_options,
        )

    async def start_cis_session(
        self,
        *,
        body: CissessionStartRequest | CissessionStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartCisSessionErrorBody]:
        """Starts a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/start"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionStartRequest | CissessionStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_cis_session_error_mapper,
            request_options=request_options,
        )

    async def stop_cis_session(
        self,
        *,
        body: CissessionStopRequest | CissessionStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopCisSessionErrorBody]:
        """Stops a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon
        Inspector service. The Amazon Inspector SSM plugin calls this API to stop a CIS scan session for the scan ID
        supplied by the service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cissession/stop"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CissessionStopRequest | CissessionStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_cis_session_error_mapper,
            request_options=request_options,
        )
