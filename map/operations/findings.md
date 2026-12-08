<!-- Generated file — do not edit; regenerated with the SDK. -->

# Findings — operations

Accessor: `client.findings` · Source: `amazon_inspector/apis/findings.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.findings.batch_get_finding_details

- **Route**: `POST /findings/details/batch/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_finding_details(*, body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetFindingDetailsResponse`
- **Returns (raw)**: `ApiResult[BatchGetFindingDetailsResponse, BatchGetFindingDetailsErrorBody]`
- **Error**: `BatchGetFindingDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsDetailsBatchGetRequest` | `amazon_inspector/models/findings_details_batch_get_request.py` |
| `FindingsDetailsBatchGetRequestDict` | `amazon_inspector/models/findings_details_batch_get_request.py` |
| `BatchGetFindingDetailsResponse` | `amazon_inspector/models/batch_get_finding_details_response.py` |
| `BatchGetFindingDetailsErrorBody` | `amazon_inspector/errors/batch_get_finding_details_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.findings.describe_findings

- **Route**: `POST /#DescribeFindings`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_findings(x_amz_target: XAmzTargetInspector2FindingsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFindingsErrorBody]`
- **Error**: `DescribeFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInspector2FindingsApiOrStr` | `amazon_inspector/models/enums/x_amz_target_inspector2_findings_api.py` |
| `DescribeFindingsErrorBody` | `amazon_inspector/errors/describe_findings_error.py` |

### client.findings.get_findings_report_status

- **Route**: `POST /reporting/status/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_findings_report_status(*, body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetFindingsReportStatusResponse`
- **Returns (raw)**: `ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatusErrorBody]`
- **Error**: `GetFindingsReportStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportingStatusGetRequest` | `amazon_inspector/models/reporting_status_get_request.py` |
| `ReportingStatusGetRequestDict` | `amazon_inspector/models/reporting_status_get_request.py` |
| `GetFindingsReportStatusResponse` | `amazon_inspector/models/get_findings_report_status_response.py` |
| `GetFindingsReportStatusErrorBody` | `amazon_inspector/errors/get_findings_report_status_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.findings.list_finding_aggregations

- **Route**: `POST /findings/aggregation/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_finding_aggregations(*, body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFindingAggregationsResponse`
- **Returns (raw)**: `ApiResult[ListFindingAggregationsResponse, ListFindingAggregationsErrorBody]`
- **Error**: `ListFindingAggregationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsAggregationListRequest` | `amazon_inspector/models/findings_aggregation_list_request.py` |
| `FindingsAggregationListRequestDict` | `amazon_inspector/models/findings_aggregation_list_request.py` |
| `ListFindingAggregationsResponse` | `amazon_inspector/models/list_finding_aggregations_response.py` |
| `ListFindingAggregationsErrorBody` | `amazon_inspector/errors/list_finding_aggregations_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.findings.list_findings

- **Route**: `POST /findings/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_findings(*, body: FindingsListRequest | FindingsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFindingsResponse`
- **Returns (raw)**: `ApiResult[ListFindingsResponse, ListFindingsErrorBody]`
- **Error**: `ListFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FindingsListRequest` | `amazon_inspector/models/findings_list_request.py` |
| `FindingsListRequestDict` | `amazon_inspector/models/findings_list_request.py` |
| `ListFindingsResponse` | `amazon_inspector/models/list_findings_response.py` |
| `ListFindingsErrorBody` | `amazon_inspector/errors/list_findings_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.findings.list_findings_inspector2_findings_api

- **Route**: `POST /#ListFindings`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_findings_inspector2_findings_api(x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFindingsInspector2FindingsApiErrorBody]`
- **Error**: `ListFindingsInspector2FindingsApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFindingsOrStr` | `amazon_inspector/models/enums/x_amz_target_list_findings.py` |
| `ListFindingsInspector2FindingsApiErrorBody` | `amazon_inspector/errors/list_findings_inspector2_findings_api_error.py` |

