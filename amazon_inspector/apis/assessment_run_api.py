from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_assessment_run_error import DeleteAssessmentRunErrorBody, delete_assessment_run_error_mapper
from ..errors.describe_assessment_runs_error import (
    DescribeAssessmentRunsErrorBody,
    describe_assessment_runs_error_mapper,
)
from ..errors.list_assessment_runs_error import ListAssessmentRunsErrorBody, list_assessment_runs_error_mapper
from ..errors.start_assessment_run_error import StartAssessmentRunErrorBody, start_assessment_run_error_mapper
from ..errors.stop_assessment_run_error import StopAssessmentRunErrorBody, stop_assessment_run_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_describe_assessment_runs import XAmzTargetDescribeAssessmentRunsOrStr
from ..models.enums.x_amz_target_list_assessment_runs import XAmzTargetListAssessmentRunsOrStr
from ..models.enums.x_amz_target_start_assessment_run import XAmzTargetStartAssessmentRunOrStr
from ..models.enums.x_amz_target_stop_assessment_run import XAmzTargetStopAssessmentRunOrStr
from ..server.server import Server


class AssessmentRunApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssessmentRunApiWithRawResponse(client, server, auth)

    def delete_assessment_run(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AssessmentRunInProgressException; InvalidInputException;
                NoSuchEntityException InternalException ServiceTemporarilyUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_assessment_run(x_amz_target, request_options=request_options))

    def describe_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_assessment_runs(x_amz_target, request_options=request_options))

    def list_assessment_runs(
        self, x_amz_target: XAmzTargetListAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the assessment runs that correspond to the assessment templates that are specified by the ARNs of the
        assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_assessment_runs(x_amz_target, request_options=request_options))

    def start_assessment_run(
        self, x_amz_target: XAmzTargetStartAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts the assessment run specified by the ARN of the assessment template. For this API to function properly,
        you must not exceed the limit of running up to 500 concurrent agents per AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AgentsAlreadyRunningAssessmentException; InvalidCrossAccountRoleException;
                InvalidInputException; LimitExceededException; NoSuchEntityException InternalException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_assessment_run(x_amz_target, request_options=request_options))

    def stop_assessment_run(
        self, x_amz_target: XAmzTargetStopAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_assessment_run(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AssessmentRunApiWithRawResponse:
        return self._with_raw_response


class AsyncAssessmentRunApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssessmentRunApiWithRawResponse(client, server, auth)

    async def delete_assessment_run(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AssessmentRunInProgressException; InvalidInputException;
                NoSuchEntityException InternalException ServiceTemporarilyUnavailableException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_assessment_run(x_amz_target, request_options=request_options)
        )

    async def describe_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_assessment_runs(x_amz_target, request_options=request_options)
        )

    async def list_assessment_runs(
        self,
        x_amz_target: XAmzTargetListAssessmentRunsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the assessment runs that correspond to the assessment templates that are specified by the ARNs of the
        assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_assessment_runs(x_amz_target, request_options=request_options))

    async def start_assessment_run(
        self,
        x_amz_target: XAmzTargetStartAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the assessment run specified by the ARN of the assessment template. For this API to function properly,
        you must not exceed the limit of running up to 500 concurrent agents per AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AgentsAlreadyRunningAssessmentException; InvalidCrossAccountRoleException;
                InvalidInputException; LimitExceededException; NoSuchEntityException InternalException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_assessment_run(x_amz_target, request_options=request_options))

    async def stop_assessment_run(
        self,
        x_amz_target: XAmzTargetStopAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException
                ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_assessment_run(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAssessmentRunApiWithRawResponse:
        return self._with_raw_response


class AssessmentRunApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_assessment_run(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAssessmentRunErrorBody]:
        """Deletes the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DeleteAssessmentRun"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_assessment_run_error_mapper,
            request_options=request_options,
        )

    def describe_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAssessmentRunsErrorBody]:
        """Describes the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeAssessmentRuns"),
            headers=[
                param[XAmzTargetDescribeAssessmentRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_assessment_runs_error_mapper,
            request_options=request_options,
        )

    def list_assessment_runs(
        self, x_amz_target: XAmzTargetListAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAssessmentRunsErrorBody]:
        """Lists the assessment runs that correspond to the assessment templates that are specified by the ARNs of the
        assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListAssessmentRuns"),
            headers=[
                param[XAmzTargetListAssessmentRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_assessment_runs_error_mapper,
            request_options=request_options,
        )

    def start_assessment_run(
        self, x_amz_target: XAmzTargetStartAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartAssessmentRunErrorBody]:
        """Starts the assessment run specified by the ARN of the assessment template. For this API to function properly,
        you must not exceed the limit of running up to 500 concurrent agents per AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#StartAssessmentRun"),
            headers=[
                param[XAmzTargetStartAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_assessment_run_error_mapper,
            request_options=request_options,
        )

    def stop_assessment_run(
        self, x_amz_target: XAmzTargetStopAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopAssessmentRunErrorBody]:
        """Stops the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#StopAssessmentRun"),
            headers=[
                param[XAmzTargetStopAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_assessment_run_error_mapper,
            request_options=request_options,
        )


class AsyncAssessmentRunApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_assessment_run(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAssessmentRunErrorBody]:
        """Deletes the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DeleteAssessmentRun"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_assessment_run_error_mapper,
            request_options=request_options,
        )

    async def describe_assessment_runs(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAssessmentRunsErrorBody]:
        """Describes the assessment runs that are specified by the ARNs of the assessment runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeAssessmentRuns"),
            headers=[
                param[XAmzTargetDescribeAssessmentRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_assessment_runs_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_runs(
        self,
        x_amz_target: XAmzTargetListAssessmentRunsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssessmentRunsErrorBody]:
        """Lists the assessment runs that correspond to the assessment templates that are specified by the ARNs of the
        assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListAssessmentRuns"),
            headers=[
                param[XAmzTargetListAssessmentRunsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_assessment_runs_error_mapper,
            request_options=request_options,
        )

    async def start_assessment_run(
        self,
        x_amz_target: XAmzTargetStartAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartAssessmentRunErrorBody]:
        """Starts the assessment run specified by the ARN of the assessment template. For this API to function properly,
        you must not exceed the limit of running up to 500 concurrent agents per AWS account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#StartAssessmentRun"),
            headers=[
                param[XAmzTargetStartAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_assessment_run_error_mapper,
            request_options=request_options,
        )

    async def stop_assessment_run(
        self,
        x_amz_target: XAmzTargetStopAssessmentRunOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopAssessmentRunErrorBody]:
        """Stops the assessment run that is specified by the ARN of the assessment run.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#StopAssessmentRun"),
            headers=[
                param[XAmzTargetStopAssessmentRunOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_assessment_run_error_mapper,
            request_options=request_options,
        )
