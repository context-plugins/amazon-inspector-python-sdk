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
from ..errors.create_assessment_template_error import (
    CreateAssessmentTemplateErrorBody,
    create_assessment_template_error_mapper,
)
from ..errors.delete_assessment_template_error import (
    DeleteAssessmentTemplateErrorBody,
    delete_assessment_template_error_mapper,
)
from ..errors.describe_assessment_templates_error import (
    DescribeAssessmentTemplatesErrorBody,
    describe_assessment_templates_error_mapper,
)
from ..errors.list_assessment_templates_error import (
    ListAssessmentTemplatesErrorBody,
    list_assessment_templates_error_mapper,
)
from ..models.enums.x_amz_target_delete_assessment_template import XAmzTargetDeleteAssessmentTemplateOrStr
from ..models.enums.x_amz_target_describe_assessment_templates import XAmzTargetDescribeAssessmentTemplatesOrStr
from ..models.enums.x_amz_target_inspector2_assessment_template_api import (
    XAmzTargetInspector2AssessmentTemplateApiOrStr,
)
from ..models.enums.x_amz_target_list_assessment_templates import XAmzTargetListAssessmentTemplatesOrStr
from ..server.server import Server


class AssessmentTemplateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssessmentTemplateApiWithRawResponse(client, server, auth)

    def create_assessment_template(
        self,
        x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an assessment template for the assessment target that is specified by the ARN of the assessment
        target. If the service-linked role isn’t already registered, this action also creates and registers a
        service-linked role to grant Amazon Inspector access to AWS Services needed to perform security assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; LimitExceededException;
                NoSuchEntityException ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_assessment_template(x_amz_target, request_options=request_options))

    def delete_assessment_template(
        self,
        x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the assessment template that is specified by the ARN of the assessment template.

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
        return unwrap(self._with_raw_response.delete_assessment_template(x_amz_target, request_options=request_options))

    def describe_assessment_templates(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the assessment templates that are specified by the ARNs of the assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_assessment_templates(x_amz_target, request_options=request_options)
        )

    def list_assessment_templates(
        self,
        x_amz_target: XAmzTargetListAssessmentTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the assessment templates that correspond to the assessment targets that are specified by the ARNs of
        the assessment targets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_assessment_templates(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AssessmentTemplateApiWithRawResponse:
        return self._with_raw_response


class AsyncAssessmentTemplateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssessmentTemplateApiWithRawResponse(client, server, auth)

    async def create_assessment_template(
        self,
        x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an assessment template for the assessment target that is specified by the ARN of the assessment
        target. If the service-linked role isn’t already registered, this action also creates and registers a
        service-linked role to grant Amazon Inspector access to AWS Services needed to perform security assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; LimitExceededException;
                NoSuchEntityException ServiceTemporarilyUnavailableException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_assessment_template(x_amz_target, request_options=request_options)
        )

    async def delete_assessment_template(
        self,
        x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the assessment template that is specified by the ARN of the assessment template.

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
            await self._with_raw_response.delete_assessment_template(x_amz_target, request_options=request_options)
        )

    async def describe_assessment_templates(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the assessment templates that are specified by the ARNs of the assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_assessment_templates(x_amz_target, request_options=request_options)
        )

    async def list_assessment_templates(
        self,
        x_amz_target: XAmzTargetListAssessmentTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the assessment templates that correspond to the assessment targets that are specified by the ARNs of
        the assessment targets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_assessment_templates(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAssessmentTemplateApiWithRawResponse:
        return self._with_raw_response


class AssessmentTemplateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_assessment_template(
        self,
        x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAssessmentTemplateErrorBody]:
        """Creates an assessment template for the assessment target that is specified by the ARN of the assessment
        target. If the service-linked role isn’t already registered, this action also creates and registers a
        service-linked role to grant Amazon Inspector access to AWS Services needed to perform security assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#CreateAssessmentTemplate"),
            headers=[
                param[XAmzTargetInspector2AssessmentTemplateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_assessment_template_error_mapper,
            request_options=request_options,
        )

    def delete_assessment_template(
        self,
        x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAssessmentTemplateErrorBody]:
        """Deletes the assessment template that is specified by the ARN of the assessment template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DeleteAssessmentTemplate"),
            headers=[
                param[XAmzTargetDeleteAssessmentTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_assessment_template_error_mapper,
            request_options=request_options,
        )

    def describe_assessment_templates(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAssessmentTemplatesErrorBody]:
        """Describes the assessment templates that are specified by the ARNs of the assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeAssessmentTemplates"),
            headers=[
                param[XAmzTargetDescribeAssessmentTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_assessment_templates_error_mapper,
            request_options=request_options,
        )

    def list_assessment_templates(
        self,
        x_amz_target: XAmzTargetListAssessmentTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssessmentTemplatesErrorBody]:
        """Lists the assessment templates that correspond to the assessment targets that are specified by the ARNs of
        the assessment targets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListAssessmentTemplates"),
            headers=[
                param[XAmzTargetListAssessmentTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_assessment_templates_error_mapper,
            request_options=request_options,
        )


class AsyncAssessmentTemplateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_assessment_template(
        self,
        x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAssessmentTemplateErrorBody]:
        """Creates an assessment template for the assessment target that is specified by the ARN of the assessment
        target. If the service-linked role isn’t already registered, this action also creates and registers a
        service-linked role to grant Amazon Inspector access to AWS Services needed to perform security assessments.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#CreateAssessmentTemplate"),
            headers=[
                param[XAmzTargetInspector2AssessmentTemplateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_assessment_template_error_mapper,
            request_options=request_options,
        )

    async def delete_assessment_template(
        self,
        x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAssessmentTemplateErrorBody]:
        """Deletes the assessment template that is specified by the ARN of the assessment template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DeleteAssessmentTemplate"),
            headers=[
                param[XAmzTargetDeleteAssessmentTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_assessment_template_error_mapper,
            request_options=request_options,
        )

    async def describe_assessment_templates(
        self,
        x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAssessmentTemplatesErrorBody]:
        """Describes the assessment templates that are specified by the ARNs of the assessment templates.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeAssessmentTemplates"),
            headers=[
                param[XAmzTargetDescribeAssessmentTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_assessment_templates_error_mapper,
            request_options=request_options,
        )

    async def list_assessment_templates(
        self,
        x_amz_target: XAmzTargetListAssessmentTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssessmentTemplatesErrorBody]:
        """Lists the assessment templates that correspond to the assessment targets that are specified by the ARNs of
        the assessment targets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListAssessmentTemplates"),
            headers=[
                param[XAmzTargetListAssessmentTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_assessment_templates_error_mapper,
            request_options=request_options,
        )
