<!-- Generated file — do not edit; regenerated with the SDK. -->

# Reporting — operations

Accessor: `client.reporting` · Source: `amazon_inspector/apis/reporting.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reporting.cancel_findings_report

- **Route**: `POST /reporting/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_findings_report(*, body: ReportingCancelRequest | ReportingCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CancelFindingsReportResponse`
- **Returns (raw)**: `ApiResult[CancelFindingsReportResponse, CancelFindingsReportErrorBody]`
- **Error**: `CancelFindingsReportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportingCancelRequest` | `amazon_inspector/models/reporting_cancel_request.py` |
| `ReportingCancelRequestDict` | `amazon_inspector/models/reporting_cancel_request.py` |
| `CancelFindingsReportResponse` | `amazon_inspector/models/cancel_findings_report_response.py` |
| `CancelFindingsReportErrorBody` | `amazon_inspector/errors/cancel_findings_report_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.reporting.create_findings_report

- **Route**: `POST /reporting/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_findings_report(*, body: ReportingCreateRequest | ReportingCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFindingsReportResponse`
- **Returns (raw)**: `ApiResult[CreateFindingsReportResponse, CreateFindingsReportErrorBody]`
- **Error**: `CreateFindingsReportErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportingCreateRequest` | `amazon_inspector/models/reporting_create_request.py` |
| `ReportingCreateRequestDict` | `amazon_inspector/models/reporting_create_request.py` |
| `CreateFindingsReportResponse` | `amazon_inspector/models/create_findings_report_response.py` |
| `CreateFindingsReportErrorBody` | `amazon_inspector/errors/create_findings_report_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.reporting.get_findings_report_status2

- **Route**: `POST /reporting/status/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_findings_report_status2(*, body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetFindingsReportStatusResponse`
- **Returns (raw)**: `ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatus2ErrorBody]`
- **Error**: `GetFindingsReportStatus2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportingStatusGetRequest` | `amazon_inspector/models/reporting_status_get_request.py` |
| `ReportingStatusGetRequestDict` | `amazon_inspector/models/reporting_status_get_request.py` |
| `GetFindingsReportStatusResponse` | `amazon_inspector/models/get_findings_report_status_response.py` |
| `GetFindingsReportStatus2ErrorBody` | `amazon_inspector/errors/get_findings_report_status2_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

