<!-- Generated file — do not edit; regenerated with the SDK. -->

# Cissession — operations

Accessor: `client.cissession` · Source: `amazon_inspector/apis/cissession.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cissession.send_cis_session_health

- **Route**: `PUT /cissession/health/send`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_cis_session_health(*, body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SendCisSessionHealthErrorBody]`
- **Error**: `SendCisSessionHealthErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CissessionHealthSendRequest` | `amazon_inspector/models/cissession_health_send_request.py` |
| `CissessionHealthSendRequestDict` | `amazon_inspector/models/cissession_health_send_request.py` |
| `SendCisSessionHealthErrorBody` | `amazon_inspector/errors/send_cis_session_health_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cissession.send_cis_session_telemetry

- **Route**: `PUT /cissession/telemetry/send`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_cis_session_telemetry(*, body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SendCisSessionTelemetryErrorBody]`
- **Error**: `SendCisSessionTelemetryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CissessionTelemetrySendRequest` | `amazon_inspector/models/cissession_telemetry_send_request.py` |
| `CissessionTelemetrySendRequestDict` | `amazon_inspector/models/cissession_telemetry_send_request.py` |
| `SendCisSessionTelemetryErrorBody` | `amazon_inspector/errors/send_cis_session_telemetry_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cissession.start_cis_session

- **Route**: `PUT /cissession/start`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_cis_session(*, body: CissessionStartRequest | CissessionStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartCisSessionErrorBody]`
- **Error**: `StartCisSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CissessionStartRequest` | `amazon_inspector/models/cissession_start_request.py` |
| `CissessionStartRequestDict` | `amazon_inspector/models/cissession_start_request.py` |
| `StartCisSessionErrorBody` | `amazon_inspector/errors/start_cis_session_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.cissession.stop_cis_session

- **Route**: `PUT /cissession/stop`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_cis_session(*, body: CissessionStopRequest | CissessionStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopCisSessionErrorBody]`
- **Error**: `StopCisSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CissessionStopRequest` | `amazon_inspector/models/cissession_stop_request.py` |
| `CissessionStopRequestDict` | `amazon_inspector/models/cissession_stop_request.py` |
| `StopCisSessionErrorBody` | `amazon_inspector/errors/stop_cis_session_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

