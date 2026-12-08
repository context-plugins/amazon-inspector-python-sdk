# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonInspectorClient](amazon_inspector/client.py)

## Accountpermissions

> Source: [Accountpermissions](amazon_inspector/apis/accountpermissions.py)

<details>
<summary><code>def list_account_permissions(*, body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccountPermissionsResponse, ListAccountPermissionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the permissions an account has to configure Amazon Inspector. If the account is a member account or standalone account with resources managed by an Organizations policy, the operation returns fewer permissions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accountpermissions.with_raw_response.list_account_permissions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountPermissionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountPermissionsErrorBody
```

**Async**

```python
result = await async_client.accountpermissions.with_raw_response.list_account_permissions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountPermissionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountPermissionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountpermissionsListRequest](amazon_inspector/models/accountpermissions_list_request.py) \| [AccountpermissionsListRequestDict](amazon_inspector/models/accountpermissions_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListAccountPermissionsResponse](amazon_inspector/models/list_account_permissions_response.py), [ListAccountPermissionsErrorBody](amazon_inspector/errors/list_account_permissions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccountPermissionsResponse](amazon_inspector/models/list_account_permissions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccountPermissionsErrorBody](amazon_inspector/errors/list_account_permissions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AssessmentRunApi

> Source: [AssessmentRunApi](amazon_inspector/apis/assessment_run_api.py)

<details>
<summary><code>def delete_assessment_run(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAssessmentRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the assessment run that is specified by the ARN of the assessment run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_run_api.with_raw_response.delete_assessment_run(
    XAmzTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssessmentRunErrorBody
```

**Async**

```python
result = await async_client.assessment_run_api.with_raw_response.delete_assessment_run(
    XAmzTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssessmentRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_inspector/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DeleteAssessmentRunErrorBody](amazon_inspector/errors/delete_assessment_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAssessmentRunErrorBody](amazon_inspector/errors/delete_assessment_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_assessment_runs(x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAssessmentRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the assessment runs that are specified by the ARNs of the assessment runs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_run_api.with_raw_response.describe_assessment_runs(
    XAmzTargetDescribeAssessmentRuns.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_RUNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAssessmentRunsErrorBody
```

**Async**

```python
result = await async_client.assessment_run_api.with_raw_response.describe_assessment_runs(
    XAmzTargetDescribeAssessmentRuns.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_RUNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAssessmentRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAssessmentRunsOrStr](amazon_inspector/models/enums/x_amz_target_describe_assessment_runs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeAssessmentRunsErrorBody](amazon_inspector/errors/describe_assessment_runs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAssessmentRunsErrorBody](amazon_inspector/errors/describe_assessment_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_runs(x_amz_target: XAmzTargetListAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAssessmentRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the assessment runs that correspond to the assessment templates that are specified by the ARNs of the assessment templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_run_api.with_raw_response.list_assessment_runs(
    XAmzTargetListAssessmentRuns.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentRunsErrorBody
```

**Async**

```python
result = await async_client.assessment_run_api.with_raw_response.list_assessment_runs(
    XAmzTargetListAssessmentRuns.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUNS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssessmentRunsOrStr](amazon_inspector/models/enums/x_amz_target_list_assessment_runs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListAssessmentRunsErrorBody](amazon_inspector/errors/list_assessment_runs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAssessmentRunsErrorBody](amazon_inspector/errors/list_assessment_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_assessment_run(x_amz_target: XAmzTargetStartAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartAssessmentRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the assessment run specified by the ARN of the assessment template. For this API to function properly, you must not exceed the limit of running up to 500 concurrent agents per AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_run_api.with_raw_response.start_assessment_run(
    XAmzTargetStartAssessmentRun.INSPECTOR_SERVICE_START_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAssessmentRunErrorBody
```

**Async**

```python
result = await async_client.assessment_run_api.with_raw_response.start_assessment_run(
    XAmzTargetStartAssessmentRun.INSPECTOR_SERVICE_START_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAssessmentRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartAssessmentRunOrStr](amazon_inspector/models/enums/x_amz_target_start_assessment_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [StartAssessmentRunErrorBody](amazon_inspector/errors/start_assessment_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartAssessmentRunErrorBody](amazon_inspector/errors/start_assessment_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_assessment_run(x_amz_target: XAmzTargetStopAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopAssessmentRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the assessment run that is specified by the ARN of the assessment run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_run_api.with_raw_response.stop_assessment_run(
    XAmzTargetStopAssessmentRun.INSPECTOR_SERVICE_STOP_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopAssessmentRunErrorBody
```

**Async**

```python
result = await async_client.assessment_run_api.with_raw_response.stop_assessment_run(
    XAmzTargetStopAssessmentRun.INSPECTOR_SERVICE_STOP_ASSESSMENT_RUN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopAssessmentRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopAssessmentRunOrStr](amazon_inspector/models/enums/x_amz_target_stop_assessment_run.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [StopAssessmentRunErrorBody](amazon_inspector/errors/stop_assessment_run_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopAssessmentRunErrorBody](amazon_inspector/errors/stop_assessment_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AssessmentTargetApi

> Source: [AssessmentTargetApi](amazon_inspector/apis/assessment_target_api.py)

<details>
<summary><code>def create_assessment_target(x_amz_target: XAmzTargetInspector2AssessmentTargetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAssessmentTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new assessment target using the ARN of the resource group that is generated by CreateResourceGroup. If resourceGroupArn is not specified, all EC2 instances in the current AWS account and region are included in the assessment target. If the service-linked role isn’t already registered, this action also creates and registers a service-linked role to grant Amazon Inspector access to AWS Services needed to perform security assessments. You can create up to 50 assessment targets per AWS account. You can run up to 500 concurrent agents per AWS account. For more information, see Amazon Inspector Assessment Targets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_target_api.with_raw_response.create_assessment_target(
    XAmzTargetInspector2AssessmentTargetApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssessmentTargetErrorBody
```

**Async**

```python
result = await async_client.assessment_target_api.with_raw_response.create_assessment_target(
    XAmzTargetInspector2AssessmentTargetApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssessmentTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInspector2AssessmentTargetApiOrStr](amazon_inspector/models/enums/x_amz_target_inspector2_assessment_target_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [CreateAssessmentTargetErrorBody](amazon_inspector/errors/create_assessment_target_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAssessmentTargetErrorBody](amazon_inspector/errors/create_assessment_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_assessment_target(x_amz_target: XAmzTargetDeleteAssessmentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAssessmentTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the assessment target that is specified by the ARN of the assessment target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_target_api.with_raw_response.delete_assessment_target(
    XAmzTargetDeleteAssessmentTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssessmentTargetErrorBody
```

**Async**

```python
result = await async_client.assessment_target_api.with_raw_response.delete_assessment_target(
    XAmzTargetDeleteAssessmentTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssessmentTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAssessmentTargetOrStr](amazon_inspector/models/enums/x_amz_target_delete_assessment_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DeleteAssessmentTargetErrorBody](amazon_inspector/errors/delete_assessment_target_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAssessmentTargetErrorBody](amazon_inspector/errors/delete_assessment_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_assessment_targets(x_amz_target: XAmzTargetDescribeAssessmentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAssessmentTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the assessment targets that are specified by the ARNs of the assessment targets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_target_api.with_raw_response.describe_assessment_targets(
    XAmzTargetDescribeAssessmentTargets.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TARGETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAssessmentTargetsErrorBody
```

**Async**

```python
result = await async_client.assessment_target_api.with_raw_response.describe_assessment_targets(
    XAmzTargetDescribeAssessmentTargets.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TARGETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAssessmentTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAssessmentTargetsOrStr](amazon_inspector/models/enums/x_amz_target_describe_assessment_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeAssessmentTargetsErrorBody](amazon_inspector/errors/describe_assessment_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAssessmentTargetsErrorBody](amazon_inspector/errors/describe_assessment_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_targets(x_amz_target: XAmzTargetListAssessmentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAssessmentTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the ARNs of the assessment targets within this AWS account. For more information about assessment targets, see Amazon Inspector Assessment Targets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_target_api.with_raw_response.list_assessment_targets(
    XAmzTargetListAssessmentTargets.INSPECTOR_SERVICE_LIST_ASSESSMENT_TARGETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentTargetsErrorBody
```

**Async**

```python
result = await async_client.assessment_target_api.with_raw_response.list_assessment_targets(
    XAmzTargetListAssessmentTargets.INSPECTOR_SERVICE_LIST_ASSESSMENT_TARGETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssessmentTargetsOrStr](amazon_inspector/models/enums/x_amz_target_list_assessment_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListAssessmentTargetsErrorBody](amazon_inspector/errors/list_assessment_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAssessmentTargetsErrorBody](amazon_inspector/errors/list_assessment_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_assessment_target(x_amz_target: XAmzTargetUpdateAssessmentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAssessmentTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the assessment target that is specified by the ARN of the assessment target. If resourceGroupArn is not specified, all EC2 instances in the current AWS account and region are included in the assessment target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_target_api.with_raw_response.update_assessment_target(
    XAmzTargetUpdateAssessmentTarget.INSPECTOR_SERVICE_UPDATE_ASSESSMENT_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssessmentTargetErrorBody
```

**Async**

```python
result = await async_client.assessment_target_api.with_raw_response.update_assessment_target(
    XAmzTargetUpdateAssessmentTarget.INSPECTOR_SERVICE_UPDATE_ASSESSMENT_TARGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssessmentTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAssessmentTargetOrStr](amazon_inspector/models/enums/x_amz_target_update_assessment_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [UpdateAssessmentTargetErrorBody](amazon_inspector/errors/update_assessment_target_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAssessmentTargetErrorBody](amazon_inspector/errors/update_assessment_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AssessmentTemplateApi

> Source: [AssessmentTemplateApi](amazon_inspector/apis/assessment_template_api.py)

<details>
<summary><code>def create_assessment_template(x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAssessmentTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an assessment template for the assessment target that is specified by the ARN of the assessment target. If the service-linked role isn’t already registered, this action also creates and registers a service-linked role to grant Amazon Inspector access to AWS Services needed to perform security assessments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_template_api.with_raw_response.create_assessment_template(
    XAmzTargetInspector2AssessmentTemplateApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TEMPLATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssessmentTemplateErrorBody
```

**Async**

```python
result = await async_client.assessment_template_api.with_raw_response.create_assessment_template(
    XAmzTargetInspector2AssessmentTemplateApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TEMPLATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssessmentTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInspector2AssessmentTemplateApiOrStr](amazon_inspector/models/enums/x_amz_target_inspector2_assessment_template_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [CreateAssessmentTemplateErrorBody](amazon_inspector/errors/create_assessment_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAssessmentTemplateErrorBody](amazon_inspector/errors/create_assessment_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_assessment_template(x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAssessmentTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the assessment template that is specified by the ARN of the assessment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_template_api.with_raw_response.delete_assessment_template(
    XAmzTargetDeleteAssessmentTemplate.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TEMPLATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssessmentTemplateErrorBody
```

**Async**

```python
result = await async_client.assessment_template_api.with_raw_response.delete_assessment_template(
    XAmzTargetDeleteAssessmentTemplate.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TEMPLATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssessmentTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAssessmentTemplateOrStr](amazon_inspector/models/enums/x_amz_target_delete_assessment_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DeleteAssessmentTemplateErrorBody](amazon_inspector/errors/delete_assessment_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAssessmentTemplateErrorBody](amazon_inspector/errors/delete_assessment_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_assessment_templates(x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAssessmentTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the assessment templates that are specified by the ARNs of the assessment templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_template_api.with_raw_response.describe_assessment_templates(
    XAmzTargetDescribeAssessmentTemplates.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TEMPLATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAssessmentTemplatesErrorBody
```

**Async**

```python
result = await async_client.assessment_template_api.with_raw_response.describe_assessment_templates(
    XAmzTargetDescribeAssessmentTemplates.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TEMPLATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAssessmentTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAssessmentTemplatesOrStr](amazon_inspector/models/enums/x_amz_target_describe_assessment_templates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeAssessmentTemplatesErrorBody](amazon_inspector/errors/describe_assessment_templates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAssessmentTemplatesErrorBody](amazon_inspector/errors/describe_assessment_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_templates(x_amz_target: XAmzTargetListAssessmentTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAssessmentTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the assessment templates that correspond to the assessment targets that are specified by the ARNs of the assessment targets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assessment_template_api.with_raw_response.list_assessment_templates(
    XAmzTargetListAssessmentTemplates.INSPECTOR_SERVICE_LIST_ASSESSMENT_TEMPLATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentTemplatesErrorBody
```

**Async**

```python
result = await async_client.assessment_template_api.with_raw_response.list_assessment_templates(
    XAmzTargetListAssessmentTemplates.INSPECTOR_SERVICE_LIST_ASSESSMENT_TEMPLATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssessmentTemplatesOrStr](amazon_inspector/models/enums/x_amz_target_list_assessment_templates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListAssessmentTemplatesErrorBody](amazon_inspector/errors/list_assessment_templates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAssessmentTemplatesErrorBody](amazon_inspector/errors/list_assessment_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Cis

> Source: [Cis](amazon_inspector/apis/cis.py)

<details>
<summary><code>def create_cis_scan_configuration(*, body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCisScanConfigurationResponse, CreateCisScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a CIS scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.create_cis_scan_configuration(
    body=CisScanConfigurationCreateRequest(
        scan_name="sample",
        security_level=SecurityLevelVariantLenxao.LEVEL_1,
        schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:34", timezone="UTC"))),
        targets=CreateCisTargets(account_ids=["SELF"], target_resource_tags={"key": ["value"]}),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCisScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCisScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.create_cis_scan_configuration(
    body=CisScanConfigurationCreateRequest(
        scan_name="sample",
        security_level=SecurityLevelVariantLenxao.LEVEL_1,
        schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:34", timezone="UTC"))),
        targets=CreateCisTargets(account_ids=["SELF"], target_resource_tags={"key": ["value"]}),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCisScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCisScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanConfigurationCreateRequest](amazon_inspector/models/cis_scan_configuration_create_request.py) \| [CisScanConfigurationCreateRequestDict](amazon_inspector/models/cis_scan_configuration_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateCisScanConfigurationResponse](amazon_inspector/models/create_cis_scan_configuration_response.py), [CreateCisScanConfigurationErrorBody](amazon_inspector/errors/create_cis_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCisScanConfigurationResponse](amazon_inspector/models/create_cis_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCisScanConfigurationErrorBody](amazon_inspector/errors/create_cis_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cis_scan_configuration(*, body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCisScanConfigurationResponse, DeleteCisScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a CIS scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.delete_cis_scan_configuration(
    body=DeleteCisScanConfigurationResponse(
        scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCisScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCisScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.delete_cis_scan_configuration(
    body=DeleteCisScanConfigurationResponse(
        scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCisScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCisScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteCisScanConfigurationResponse](amazon_inspector/models/delete_cis_scan_configuration_response.py) \| [DeleteCisScanConfigurationResponseDict](amazon_inspector/models/delete_cis_scan_configuration_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DeleteCisScanConfigurationResponse](amazon_inspector/models/delete_cis_scan_configuration_response.py), [DeleteCisScanConfigurationErrorBody](amazon_inspector/errors/delete_cis_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCisScanConfigurationResponse](amazon_inspector/models/delete_cis_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCisScanConfigurationErrorBody](amazon_inspector/errors/delete_cis_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cis_scan_report(*, body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCisScanReportResponse, GetCisScanReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a CIS scan report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.get_cis_scan_report(
    body=CisScanReportGetRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        report_format=ReportFormat.PDF,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCisScanReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCisScanReportErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.get_cis_scan_report(
    body=CisScanReportGetRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        report_format=ReportFormat.PDF,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCisScanReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCisScanReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanReportGetRequest](amazon_inspector/models/cis_scan_report_get_request.py) \| [CisScanReportGetRequestDict](amazon_inspector/models/cis_scan_report_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetCisScanReportResponse](amazon_inspector/models/get_cis_scan_report_response.py), [GetCisScanReportErrorBody](amazon_inspector/errors/get_cis_scan_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCisScanReportResponse](amazon_inspector/models/get_cis_scan_report_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCisScanReportErrorBody](amazon_inspector/errors/get_cis_scan_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cis_scan_result_details(*, body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCisScanResultDetailsResponse, GetCisScanResultDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves CIS scan result details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.get_cis_scan_result_details(
    body=CisScanResultDetailsGetRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        target_resource_id="i-12341234",
        account_id="123412341234",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCisScanResultDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCisScanResultDetailsErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.get_cis_scan_result_details(
    body=CisScanResultDetailsGetRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        target_resource_id="i-12341234",
        account_id="123412341234",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCisScanResultDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCisScanResultDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanResultDetailsGetRequest](amazon_inspector/models/cis_scan_result_details_get_request.py) \| [CisScanResultDetailsGetRequestDict](amazon_inspector/models/cis_scan_result_details_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetCisScanResultDetailsResponse](amazon_inspector/models/get_cis_scan_result_details_response.py), [GetCisScanResultDetailsErrorBody](amazon_inspector/errors/get_cis_scan_result_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCisScanResultDetailsResponse](amazon_inspector/models/get_cis_scan_result_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCisScanResultDetailsErrorBody](amazon_inspector/errors/get_cis_scan_result_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cis_scan_configurations(*, body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCisScanConfigurationsResponse, ListCisScanConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists CIS scan configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.list_cis_scan_configurations(body=CisScanConfigurationListRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScanConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScanConfigurationsErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.list_cis_scan_configurations(body=CisScanConfigurationListRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScanConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScanConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanConfigurationListRequest](amazon_inspector/models/cis_scan_configuration_list_request.py) \| [CisScanConfigurationListRequestDict](amazon_inspector/models/cis_scan_configuration_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCisScanConfigurationsResponse](amazon_inspector/models/list_cis_scan_configurations_response.py), [ListCisScanConfigurationsErrorBody](amazon_inspector/errors/list_cis_scan_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCisScanConfigurationsResponse](amazon_inspector/models/list_cis_scan_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCisScanConfigurationsErrorBody](amazon_inspector/errors/list_cis_scan_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cis_scan_results_aggregated_by_checks(*, body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCisScanResultsAggregatedByChecksResponse, ListCisScanResultsAggregatedByChecksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists scan results aggregated by checks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.list_cis_scan_results_aggregated_by_checks(
    body=CisScanResultCheckListRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScanResultsAggregatedByChecksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScanResultsAggregatedByChecksErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.list_cis_scan_results_aggregated_by_checks(
    body=CisScanResultCheckListRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScanResultsAggregatedByChecksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScanResultsAggregatedByChecksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanResultCheckListRequest](amazon_inspector/models/cis_scan_result_check_list_request.py) \| [CisScanResultCheckListRequestDict](amazon_inspector/models/cis_scan_result_check_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCisScanResultsAggregatedByChecksResponse](amazon_inspector/models/list_cis_scan_results_aggregated_by_checks_response.py), [ListCisScanResultsAggregatedByChecksErrorBody](amazon_inspector/errors/list_cis_scan_results_aggregated_by_checks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCisScanResultsAggregatedByChecksResponse](amazon_inspector/models/list_cis_scan_results_aggregated_by_checks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCisScanResultsAggregatedByChecksErrorBody](amazon_inspector/errors/list_cis_scan_results_aggregated_by_checks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cis_scan_results_aggregated_by_target_resource(*, body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCisScanResultsAggregatedByTargetResourceResponse, ListCisScanResultsAggregatedByTargetResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists scan results aggregated by a target resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.list_cis_scan_results_aggregated_by_target_resource(
    body=CisScanResultResourceListRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScanResultsAggregatedByTargetResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScanResultsAggregatedByTargetResourceErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.list_cis_scan_results_aggregated_by_target_resource(
    body=CisScanResultResourceListRequest(
        scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScanResultsAggregatedByTargetResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScanResultsAggregatedByTargetResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanResultResourceListRequest](amazon_inspector/models/cis_scan_result_resource_list_request.py) \| [CisScanResultResourceListRequestDict](amazon_inspector/models/cis_scan_result_resource_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCisScanResultsAggregatedByTargetResourceResponse](amazon_inspector/models/list_cis_scan_results_aggregated_by_target_resource_response.py), [ListCisScanResultsAggregatedByTargetResourceErrorBody](amazon_inspector/errors/list_cis_scan_results_aggregated_by_target_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCisScanResultsAggregatedByTargetResourceResponse](amazon_inspector/models/list_cis_scan_results_aggregated_by_target_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCisScanResultsAggregatedByTargetResourceErrorBody](amazon_inspector/errors/list_cis_scan_results_aggregated_by_target_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cis_scans(*, body: CisScanListRequest | CisScanListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCisScansResponse, ListCisScansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a CIS scan list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.list_cis_scans(body=CisScanListRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScansErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.list_cis_scans(body=CisScanListRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCisScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCisScansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanListRequest](amazon_inspector/models/cis_scan_list_request.py) \| [CisScanListRequestDict](amazon_inspector/models/cis_scan_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCisScansResponse](amazon_inspector/models/list_cis_scans_response.py), [ListCisScansErrorBody](amazon_inspector/errors/list_cis_scans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCisScansResponse](amazon_inspector/models/list_cis_scans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCisScansErrorBody](amazon_inspector/errors/list_cis_scans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cis_scan_configuration(*, body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCisScanConfigurationResponse, UpdateCisScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a CIS scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cis.with_raw_response.update_cis_scan_configuration(
    body=CisScanConfigurationUpdateRequest(
        scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
        scan_name="sample_new",
        security_level=SecurityLevelVariantLenxao.LEVEL_2,
        schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:56", timezone="UTC"))),
        targets=UpdateCisTargets(account_ids=["SELF"], target_resource_tags={"key2": ["value2"]}),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCisScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCisScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.cis.with_raw_response.update_cis_scan_configuration(
    body=CisScanConfigurationUpdateRequest(
        scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
        scan_name="sample_new",
        security_level=SecurityLevelVariantLenxao.LEVEL_2,
        schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:56", timezone="UTC"))),
        targets=UpdateCisTargets(account_ids=["SELF"], target_resource_tags={"key2": ["value2"]}),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCisScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCisScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CisScanConfigurationUpdateRequest](amazon_inspector/models/cis_scan_configuration_update_request.py) \| [CisScanConfigurationUpdateRequestDict](amazon_inspector/models/cis_scan_configuration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateCisScanConfigurationResponse](amazon_inspector/models/update_cis_scan_configuration_response.py), [UpdateCisScanConfigurationErrorBody](amazon_inspector/errors/update_cis_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCisScanConfigurationResponse](amazon_inspector/models/update_cis_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCisScanConfigurationErrorBody](amazon_inspector/errors/update_cis_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Cissession

> Source: [Cissession](amazon_inspector/apis/cissession.py)

<details>
<summary><code>def send_cis_session_health(*, body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SendCisSessionHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a CIS session health. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID supplied by the service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cissession.with_raw_response.send_cis_session_health(
    body=CissessionHealthSendRequest(
        scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38", session_token="624b746d-e080-44ae-8c1d-48e653365a31"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendCisSessionHealthErrorBody
```

**Async**

```python
result = await async_client.cissession.with_raw_response.send_cis_session_health(
    body=CissessionHealthSendRequest(
        scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38", session_token="624b746d-e080-44ae-8c1d-48e653365a31"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendCisSessionHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CissessionHealthSendRequest](amazon_inspector/models/cissession_health_send_request.py) \| [CissessionHealthSendRequestDict](amazon_inspector/models/cissession_health_send_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [SendCisSessionHealthErrorBody](amazon_inspector/errors/send_cis_session_health_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[SendCisSessionHealthErrorBody](amazon_inspector/errors/send_cis_session_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_cis_session_telemetry(*, body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SendCisSessionTelemetryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a CIS session telemetry. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID supplied by the service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cissession.with_raw_response.send_cis_session_telemetry()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendCisSessionTelemetryErrorBody
```

**Async**

```python
result = await async_client.cissession.with_raw_response.send_cis_session_telemetry()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendCisSessionTelemetryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CissessionTelemetrySendRequest](amazon_inspector/models/cissession_telemetry_send_request.py) \| [CissessionTelemetrySendRequestDict](amazon_inspector/models/cissession_telemetry_send_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [SendCisSessionTelemetryErrorBody](amazon_inspector/errors/send_cis_session_telemetry_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[SendCisSessionTelemetryErrorBody](amazon_inspector/errors/send_cis_session_telemetry_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_cis_session(*, body: CissessionStartRequest | CissessionStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StartCisSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID supplied by the service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cissession.with_raw_response.start_cis_session(
    body=CissessionStartRequest(
        scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38",
        message=StartCisSessionMessage(session_token="624b746d-e080-44ae-8c1d-48e653365a31"),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCisSessionErrorBody
```

**Async**

```python
result = await async_client.cissession.with_raw_response.start_cis_session(
    body=CissessionStartRequest(
        scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38",
        message=StartCisSessionMessage(session_token="624b746d-e080-44ae-8c1d-48e653365a31"),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCisSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CissessionStartRequest](amazon_inspector/models/cissession_start_request.py) \| [CissessionStartRequestDict](amazon_inspector/models/cissession_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [StartCisSessionErrorBody](amazon_inspector/errors/start_cis_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StartCisSessionErrorBody](amazon_inspector/errors/start_cis_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_cis_session(*, body: CissessionStopRequest | CissessionStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopCisSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to stop a CIS scan session for the scan ID supplied by the service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cissession.with_raw_response.stop_cis_session(
    body=CissessionStopRequest(
        scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38",
        session_token="624b746d-e080-44ae-8c1d-48e653365a31",
        message=StopCisSessionMessage(
            status=StatusStopCisSessionMessage.FAILED,
            reason="Failure Reason",
            progress=StopCisMessageProgress(
                total_checks=10,
                successful_checks=5,
                failed_checks=0,
                not_evaluated_checks=2,
                unknown_checks=0,
                not_applicable_checks=0,
                informational_checks=1,
                error_checks=1,
            ),
            compute_platform=ComputePlatform(vendor="canonical", product="ubuntu", version="20.04"),
            benchmark_version="2.0.0",
            benchmark_profile="xccdf_org.cisecurity.benchmarks_profile_Level_1",
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCisSessionErrorBody
```

**Async**

```python
result = await async_client.cissession.with_raw_response.stop_cis_session(
    body=CissessionStopRequest(
        scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38",
        session_token="624b746d-e080-44ae-8c1d-48e653365a31",
        message=StopCisSessionMessage(
            status=StatusStopCisSessionMessage.FAILED,
            reason="Failure Reason",
            progress=StopCisMessageProgress(
                total_checks=10,
                successful_checks=5,
                failed_checks=0,
                not_evaluated_checks=2,
                unknown_checks=0,
                not_applicable_checks=0,
                informational_checks=1,
                error_checks=1,
            ),
            compute_platform=ComputePlatform(vendor="canonical", product="ubuntu", version="20.04"),
            benchmark_version="2.0.0",
            benchmark_profile="xccdf_org.cisecurity.benchmarks_profile_Level_1",
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCisSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CissessionStopRequest](amazon_inspector/models/cissession_stop_request.py) \| [CissessionStopRequestDict](amazon_inspector/models/cissession_stop_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [StopCisSessionErrorBody](amazon_inspector/errors/stop_cis_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopCisSessionErrorBody](amazon_inspector/errors/stop_cis_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Codesecurity

> Source: [Codesecurity](amazon_inspector/apis/codesecurity.py)

<details>
<summary><code>def batch_associate_code_security_scan_configuration(*, body: CodesecurityScanConfigurationBatchAssociateRequest | CodesecurityScanConfigurationBatchAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchAssociateCodeSecurityScanConfigurationResponse, BatchAssociateCodeSecurityScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates multiple code repositories with an Amazon Inspector code security scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.batch_associate_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAssociateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.batch_associate_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAssociateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateCodeSecurityScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanConfigurationBatchAssociateRequest](amazon_inspector/models/codesecurity_scan_configuration_batch_associate_request.py) \| [CodesecurityScanConfigurationBatchAssociateRequestDict](amazon_inspector/models/codesecurity_scan_configuration_batch_associate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchAssociateCodeSecurityScanConfigurationResponse](amazon_inspector/models/batch_associate_code_security_scan_configuration_response.py), [BatchAssociateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/batch_associate_code_security_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchAssociateCodeSecurityScanConfigurationResponse](amazon_inspector/models/batch_associate_code_security_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchAssociateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/batch_associate_code_security_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_disassociate_code_security_scan_configuration(*, body: CodesecurityScanConfigurationBatchDisassociateRequest | CodesecurityScanConfigurationBatchDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDisassociateCodeSecurityScanConfigurationResponse, BatchDisassociateCodeSecurityScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates multiple code repositories from an Amazon Inspector code security scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.batch_disassociate_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDisassociateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.batch_disassociate_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDisassociateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateCodeSecurityScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanConfigurationBatchDisassociateRequest](amazon_inspector/models/codesecurity_scan_configuration_batch_disassociate_request.py) \| [CodesecurityScanConfigurationBatchDisassociateRequestDict](amazon_inspector/models/codesecurity_scan_configuration_batch_disassociate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchDisassociateCodeSecurityScanConfigurationResponse](amazon_inspector/models/batch_disassociate_code_security_scan_configuration_response.py), [BatchDisassociateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/batch_disassociate_code_security_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDisassociateCodeSecurityScanConfigurationResponse](amazon_inspector/models/batch_disassociate_code_security_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDisassociateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/batch_disassociate_code_security_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_code_security_integration(*, body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCodeSecurityIntegrationResponse, CreateCodeSecurityIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a code security integration with a source code repository provider. After calling the CreateCodeSecurityIntegration operation, you complete authentication and authorization with your provider. Next you call the UpdateCodeSecurityIntegration operation to provide the details to complete the integration setup

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.create_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCodeSecurityIntegrationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.create_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCodeSecurityIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityIntegrationCreateRequest](amazon_inspector/models/codesecurity_integration_create_request.py) \| [CodesecurityIntegrationCreateRequestDict](amazon_inspector/models/codesecurity_integration_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateCodeSecurityIntegrationResponse](amazon_inspector/models/create_code_security_integration_response.py), [CreateCodeSecurityIntegrationErrorBody](amazon_inspector/errors/create_code_security_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCodeSecurityIntegrationResponse](amazon_inspector/models/create_code_security_integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCodeSecurityIntegrationErrorBody](amazon_inspector/errors/create_code_security_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_inspector/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_code_security_scan_configuration(*, body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCodeSecurityScanConfigurationResponse, CreateCodeSecurityScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a scan configuration for code security scanning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.create_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.create_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCodeSecurityScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanConfigurationCreateRequest](amazon_inspector/models/codesecurity_scan_configuration_create_request.py) \| [CodesecurityScanConfigurationCreateRequestDict](amazon_inspector/models/codesecurity_scan_configuration_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateCodeSecurityScanConfigurationResponse](amazon_inspector/models/create_code_security_scan_configuration_response.py), [CreateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/create_code_security_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCodeSecurityScanConfigurationResponse](amazon_inspector/models/create_code_security_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/create_code_security_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_inspector/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_code_security_integration(*, body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCodeSecurityIntegrationResponse, DeleteCodeSecurityIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a code security integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.delete_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCodeSecurityIntegrationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.delete_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCodeSecurityIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityIntegrationDeleteRequest](amazon_inspector/models/codesecurity_integration_delete_request.py) \| [CodesecurityIntegrationDeleteRequestDict](amazon_inspector/models/codesecurity_integration_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DeleteCodeSecurityIntegrationResponse](amazon_inspector/models/delete_code_security_integration_response.py), [DeleteCodeSecurityIntegrationErrorBody](amazon_inspector/errors/delete_code_security_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCodeSecurityIntegrationResponse](amazon_inspector/models/delete_code_security_integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCodeSecurityIntegrationErrorBody](amazon_inspector/errors/delete_code_security_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_code_security_scan_configuration(*, body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCodeSecurityScanConfigurationResponse, DeleteCodeSecurityScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a code security scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.delete_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.delete_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCodeSecurityScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanConfigurationDeleteRequest](amazon_inspector/models/codesecurity_scan_configuration_delete_request.py) \| [CodesecurityScanConfigurationDeleteRequestDict](amazon_inspector/models/codesecurity_scan_configuration_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DeleteCodeSecurityScanConfigurationResponse](amazon_inspector/models/delete_code_security_scan_configuration_response.py), [DeleteCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/delete_code_security_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCodeSecurityScanConfigurationResponse](amazon_inspector/models/delete_code_security_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/delete_code_security_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_code_security_integration(*, body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCodeSecurityIntegrationResponse, GetCodeSecurityIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a code security integration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.get_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCodeSecurityIntegrationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.get_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCodeSecurityIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityIntegrationGetRequest](amazon_inspector/models/codesecurity_integration_get_request.py) \| [CodesecurityIntegrationGetRequestDict](amazon_inspector/models/codesecurity_integration_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetCodeSecurityIntegrationResponse](amazon_inspector/models/get_code_security_integration_response.py), [GetCodeSecurityIntegrationErrorBody](amazon_inspector/errors/get_code_security_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCodeSecurityIntegrationResponse](amazon_inspector/models/get_code_security_integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCodeSecurityIntegrationErrorBody](amazon_inspector/errors/get_code_security_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_code_security_scan(*, body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCodeSecurityScanResponse, GetCodeSecurityScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a specific code security scan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.get_code_security_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCodeSecurityScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCodeSecurityScanErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.get_code_security_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCodeSecurityScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCodeSecurityScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanGetRequest](amazon_inspector/models/codesecurity_scan_get_request.py) \| [CodesecurityScanGetRequestDict](amazon_inspector/models/codesecurity_scan_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetCodeSecurityScanResponse](amazon_inspector/models/get_code_security_scan_response.py), [GetCodeSecurityScanErrorBody](amazon_inspector/errors/get_code_security_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCodeSecurityScanResponse](amazon_inspector/models/get_code_security_scan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCodeSecurityScanErrorBody](amazon_inspector/errors/get_code_security_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_code_security_scan_configuration(*, body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCodeSecurityScanConfigurationResponse, GetCodeSecurityScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a code security scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.get_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.get_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCodeSecurityScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanConfigurationGetRequest](amazon_inspector/models/codesecurity_scan_configuration_get_request.py) \| [CodesecurityScanConfigurationGetRequestDict](amazon_inspector/models/codesecurity_scan_configuration_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetCodeSecurityScanConfigurationResponse](amazon_inspector/models/get_code_security_scan_configuration_response.py), [GetCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/get_code_security_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCodeSecurityScanConfigurationResponse](amazon_inspector/models/get_code_security_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/get_code_security_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_code_security_integrations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCodeSecurityIntegrationsResponse, ListCodeSecurityIntegrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all code security integrations in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.list_code_security_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCodeSecurityIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCodeSecurityIntegrationsErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.list_code_security_integrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCodeSecurityIntegrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCodeSecurityIntegrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCodeSecurityIntegrationsResponse](amazon_inspector/models/list_code_security_integrations_response.py), [ListCodeSecurityIntegrationsErrorBody](amazon_inspector/errors/list_code_security_integrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCodeSecurityIntegrationsResponse](amazon_inspector/models/list_code_security_integrations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCodeSecurityIntegrationsErrorBody](amazon_inspector/errors/list_code_security_integrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_code_security_scan_configuration_associations(*, next_token: str | None = None, max_results: int | None = None, body: CodesecurityScanConfigurationAssociationsListRequest | CodesecurityScanConfigurationAssociationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCodeSecurityScanConfigurationAssociationsResponse, ListCodeSecurityScanConfigurationAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the associations between code repositories and Amazon Inspector code security scan configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.list_code_security_scan_configuration_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCodeSecurityScanConfigurationAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCodeSecurityScanConfigurationAssociationsErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.list_code_security_scan_configuration_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCodeSecurityScanConfigurationAssociationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCodeSecurityScanConfigurationAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the response. If your request would return more than the maximum the response will return a nextToken value, use this value when you call the action again to get the remaining results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CodesecurityScanConfigurationAssociationsListRequest](amazon_inspector/models/codesecurity_scan_configuration_associations_list_request.py) \| [CodesecurityScanConfigurationAssociationsListRequestDict](amazon_inspector/models/codesecurity_scan_configuration_associations_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCodeSecurityScanConfigurationAssociationsResponse](amazon_inspector/models/list_code_security_scan_configuration_associations_response.py), [ListCodeSecurityScanConfigurationAssociationsErrorBody](amazon_inspector/errors/list_code_security_scan_configuration_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCodeSecurityScanConfigurationAssociationsResponse](amazon_inspector/models/list_code_security_scan_configuration_associations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCodeSecurityScanConfigurationAssociationsErrorBody](amazon_inspector/errors/list_code_security_scan_configuration_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_code_security_scan_configurations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCodeSecurityScanConfigurationsResponse, ListCodeSecurityScanConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all code security scan configurations in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.list_code_security_scan_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCodeSecurityScanConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCodeSecurityScanConfigurationsErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.list_code_security_scan_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCodeSecurityScanConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCodeSecurityScanConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in a single call.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCodeSecurityScanConfigurationsResponse](amazon_inspector/models/list_code_security_scan_configurations_response.py), [ListCodeSecurityScanConfigurationsErrorBody](amazon_inspector/errors/list_code_security_scan_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCodeSecurityScanConfigurationsResponse](amazon_inspector/models/list_code_security_scan_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCodeSecurityScanConfigurationsErrorBody](amazon_inspector/errors/list_code_security_scan_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_code_security_scan(*, body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartCodeSecurityScanResponse, StartCodeSecurityScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a code security scan on a specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.start_code_security_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartCodeSecurityScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCodeSecurityScanErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.start_code_security_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartCodeSecurityScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCodeSecurityScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanStartRequest](amazon_inspector/models/codesecurity_scan_start_request.py) \| [CodesecurityScanStartRequestDict](amazon_inspector/models/codesecurity_scan_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[StartCodeSecurityScanResponse](amazon_inspector/models/start_code_security_scan_response.py), [StartCodeSecurityScanErrorBody](amazon_inspector/errors/start_code_security_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartCodeSecurityScanResponse](amazon_inspector/models/start_code_security_scan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartCodeSecurityScanErrorBody](amazon_inspector/errors/start_code_security_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_code_security_integration(*, body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCodeSecurityIntegrationResponse, UpdateCodeSecurityIntegrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing code security integration. After calling the CreateCodeSecurityIntegration operation, you complete authentication and authorization with your provider. Next you call the UpdateCodeSecurityIntegration operation to provide the details to complete the integration setup

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.update_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCodeSecurityIntegrationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.update_code_security_integration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCodeSecurityIntegrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCodeSecurityIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityIntegrationUpdateRequest](amazon_inspector/models/codesecurity_integration_update_request.py) \| [CodesecurityIntegrationUpdateRequestDict](amazon_inspector/models/codesecurity_integration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateCodeSecurityIntegrationResponse](amazon_inspector/models/update_code_security_integration_response.py), [UpdateCodeSecurityIntegrationErrorBody](amazon_inspector/errors/update_code_security_integration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCodeSecurityIntegrationResponse](amazon_inspector/models/update_code_security_integration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCodeSecurityIntegrationErrorBody](amazon_inspector/errors/update_code_security_integration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_code_security_scan_configuration(*, body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCodeSecurityScanConfigurationResponse, UpdateCodeSecurityScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing code security scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesecurity.with_raw_response.update_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.codesecurity.with_raw_response.update_code_security_scan_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCodeSecurityScanConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCodeSecurityScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesecurityScanConfigurationUpdateRequest](amazon_inspector/models/codesecurity_scan_configuration_update_request.py) \| [CodesecurityScanConfigurationUpdateRequestDict](amazon_inspector/models/codesecurity_scan_configuration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateCodeSecurityScanConfigurationResponse](amazon_inspector/models/update_code_security_scan_configuration_response.py), [UpdateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/update_code_security_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCodeSecurityScanConfigurationResponse](amazon_inspector/models/update_code_security_scan_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/update_code_security_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Codesnippet

> Source: [Codesnippet](amazon_inspector/apis/codesnippet.py)

<details>
<summary><code>def batch_get_code_snippet(*, body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetCodeSnippetResponse, BatchGetCodeSnippetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.codesnippet.with_raw_response.batch_get_code_snippet()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetCodeSnippetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCodeSnippetErrorBody
```

**Async**

```python
result = await async_client.codesnippet.with_raw_response.batch_get_code_snippet()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetCodeSnippetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetCodeSnippetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CodesnippetBatchgetRequest](amazon_inspector/models/codesnippet_batchget_request.py) \| [CodesnippetBatchgetRequestDict](amazon_inspector/models/codesnippet_batchget_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchGetCodeSnippetResponse](amazon_inspector/models/batch_get_code_snippet_response.py), [BatchGetCodeSnippetErrorBody](amazon_inspector/errors/batch_get_code_snippet_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetCodeSnippetResponse](amazon_inspector/models/batch_get_code_snippet_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetCodeSnippetErrorBody](amazon_inspector/errors/batch_get_code_snippet_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Configuration

> Source: [Configuration](amazon_inspector/apis/configuration.py)

<details>
<summary><code>def get_configuration(*, body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves setting configurations for Amazon Inspector scans. If you specify an accountId, this operation returns the scan configuration for that member account. You must be the delegated administrator for the specified member account. If you do not specify an accountId, this operation returns your own scan configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuration.with_raw_response.get_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfigurationErrorBody
```

**Async**

```python
result = await async_client.configuration.with_raw_response.get_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConfigurationGetRequest](amazon_inspector/models/configuration_get_request.py) \| [ConfigurationGetRequestDict](amazon_inspector/models/configuration_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetConfigurationResponse](amazon_inspector/models/get_configuration_response.py), [GetConfigurationErrorBody](amazon_inspector/errors/get_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConfigurationResponse](amazon_inspector/models/get_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConfigurationErrorBody](amazon_inspector/errors/get_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_configuration(*, body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the scan configuration for your Amazon Inspector account. If you don't specify an accountId, this operation updates the delegated administrator's configuration and propagates it to member accounts that have not been individually configured. If you specify an accountId, this operation updates that member account's configuration. Only the delegated administrator can specify an accountId; member accounts cannot call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.configuration.with_raw_response.update_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfigurationErrorBody
```

**Async**

```python
result = await async_client.configuration.with_raw_response.update_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConfigurationUpdateRequest](amazon_inspector/models/configuration_update_request.py) \| [ConfigurationUpdateRequestDict](amazon_inspector/models/configuration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateConfigurationErrorBody](amazon_inspector/errors/update_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConfigurationErrorBody](amazon_inspector/errors/update_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ConnectorApi

> Source: [ConnectorApi](amazon_inspector/apis/connector_api.py)

<details>
<summary><code>def create_connector(*, body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectorResponse, CreateConnectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.create_connector(
    body=ConnectorCreateRequest(
        name="my-azure-connector",
        description="Azure subscription scanner",
        provider_detail=ProviderDetailCreate(
            azure=AzureProviderDetailCreate(
                aws_config_connector_arn="arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
                scope_configuration=AzureScopeConfigurationInput(
                    vm_scanning=ScopeConfigurationInput(
                        scope_type=ScopeType.SUBSCRIPTION, scope_values=["552802f5-1492-4184-bbae-7291c9939b16"]
                    ),
                ),
                azure_regions=["eastus"],
                auto_install_vm_scanner=True,
            ),
        ),
        tags={"env": "prod", "owner": "security-team"},
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.create_connector(
    body=ConnectorCreateRequest(
        name="my-azure-connector",
        description="Azure subscription scanner",
        provider_detail=ProviderDetailCreate(
            azure=AzureProviderDetailCreate(
                aws_config_connector_arn="arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
                scope_configuration=AzureScopeConfigurationInput(
                    vm_scanning=ScopeConfigurationInput(
                        scope_type=ScopeType.SUBSCRIPTION, scope_values=["552802f5-1492-4184-bbae-7291c9939b16"]
                    ),
                ),
                azure_regions=["eastus"],
                auto_install_vm_scanner=True,
            ),
        ),
        tags={"env": "prod", "owner": "security-team"},
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectorCreateRequest](amazon_inspector/models/connector_create_request.py) \| [ConnectorCreateRequestDict](amazon_inspector/models/connector_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateConnectorResponse](amazon_inspector/models/create_connector_response.py), [CreateConnectorErrorBody](amazon_inspector/errors/create_connector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectorResponse](amazon_inspector/models/create_connector_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectorErrorBody](amazon_inspector/errors/create_connector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_inspector/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connector(*, body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConnectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a connector from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.delete_connector(
    body=ConnectorDeleteRequest(
        connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.delete_connector(
    body=ConnectorDeleteRequest(
        connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectorDeleteRequest](amazon_inspector/models/connector_delete_request.py) \| [ConnectorDeleteRequestDict](amazon_inspector/models/connector_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConnectorErrorBody](amazon_inspector/errors/delete_connector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectorErrorBody](amazon_inspector/errors/delete_connector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connectors(*, body: ConnectorListRequest | ConnectorListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists connectors in your account. Results are paginated. Use the nextToken parameter to retrieve the next page of results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.list_connectors(
    body=ConnectorListRequest(
        max_results=10,
        filter_criteria=ConnectorFilterCriteria(
            connector_type=[ConnectorTypeFilter(value=ValueInspector2ConnectorApi.CUSTOMER_MANAGED)],
            provider=[ProviderFilter()],
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorsErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.list_connectors(
    body=ConnectorListRequest(
        max_results=10,
        filter_criteria=ConnectorFilterCriteria(
            connector_type=[ConnectorTypeFilter(value=ValueInspector2ConnectorApi.CUSTOMER_MANAGED)],
            provider=[ProviderFilter()],
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectorListRequest](amazon_inspector/models/connector_list_request.py) \| [ConnectorListRequestDict](amazon_inspector/models/connector_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListConnectorsResponse](amazon_inspector/models/list_connectors_response.py), [ListConnectorsErrorBody](amazon_inspector/errors/list_connectors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectorsResponse](amazon_inspector/models/list_connectors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectorsErrorBody](amazon_inspector/errors/list_connectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connector(*, body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConnectorResponse, UpdateConnectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description or provider-specific configuration details of an existing connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.update_connector(
    body=ConnectorUpdateRequest(
        connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a",
        provider_detail=ProviderDetailUpdate(azure=AzureProviderDetailUpdate(azure_regions=["eastus", "westus"])),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.update_connector(
    body=ConnectorUpdateRequest(
        connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a",
        provider_detail=ProviderDetailUpdate(azure=AzureProviderDetailUpdate(azure_regions=["eastus", "westus"])),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectorResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectorUpdateRequest](amazon_inspector/models/connector_update_request.py) \| [ConnectorUpdateRequestDict](amazon_inspector/models/connector_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateConnectorResponse](amazon_inspector/models/update_connector_response.py), [UpdateConnectorErrorBody](amazon_inspector/errors/update_connector_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConnectorResponse](amazon_inspector/models/update_connector_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectorErrorBody](amazon_inspector/errors/update_connector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Coverage

> Source: [Coverage](amazon_inspector/apis/coverage.py)

<details>
<summary><code>def list_coverage(*, body: CoverageListRequest | CoverageListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoverageResponse, ListCoverageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists coverage details for your environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.coverage.with_raw_response.list_coverage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverageErrorBody
```

**Async**

```python
result = await async_client.coverage.with_raw_response.list_coverage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CoverageListRequest](amazon_inspector/models/coverage_list_request.py) \| [CoverageListRequestDict](amazon_inspector/models/coverage_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCoverageResponse](amazon_inspector/models/list_coverage_response.py), [ListCoverageErrorBody](amazon_inspector/errors/list_coverage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoverageResponse](amazon_inspector/models/list_coverage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoverageErrorBody](amazon_inspector/errors/list_coverage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_coverage_statistics(*, body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoverageStatisticsResponse, ListCoverageStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon Inspector coverage statistics for your environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.coverage.with_raw_response.list_coverage_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverageStatisticsErrorBody
```

**Async**

```python
result = await async_client.coverage.with_raw_response.list_coverage_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoverageStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoverageStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CoverageStatisticsListRequest](amazon_inspector/models/coverage_statistics_list_request.py) \| [CoverageStatisticsListRequestDict](amazon_inspector/models/coverage_statistics_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListCoverageStatisticsResponse](amazon_inspector/models/list_coverage_statistics_response.py), [ListCoverageStatisticsErrorBody](amazon_inspector/errors/list_coverage_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoverageStatisticsResponse](amazon_inspector/models/list_coverage_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoverageStatisticsErrorBody](amazon_inspector/errors/list_coverage_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Delegatedadminaccounts

> Source: [Delegatedadminaccounts](amazon_inspector/apis/delegatedadminaccounts.py)

<details>
<summary><code>def disable_delegated_admin_account(*, body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisableDelegatedAdminAccountResponse, DisableDelegatedAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the Amazon Inspector delegated administrator for your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegatedadminaccounts.with_raw_response.disable_delegated_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisableDelegatedAdminAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableDelegatedAdminAccountErrorBody
```

**Async**

```python
result = await async_client.delegatedadminaccounts.with_raw_response.disable_delegated_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisableDelegatedAdminAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableDelegatedAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DelegatedadminaccountsDisableRequest](amazon_inspector/models/delegatedadminaccounts_disable_request.py) \| [DelegatedadminaccountsDisableRequestDict](amazon_inspector/models/delegatedadminaccounts_disable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DisableDelegatedAdminAccountResponse](amazon_inspector/models/disable_delegated_admin_account_response.py), [DisableDelegatedAdminAccountErrorBody](amazon_inspector/errors/disable_delegated_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisableDelegatedAdminAccountResponse](amazon_inspector/models/disable_delegated_admin_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisableDelegatedAdminAccountErrorBody](amazon_inspector/errors/disable_delegated_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_delegated_admin_account(*, body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EnableDelegatedAdminAccountResponse, EnableDelegatedAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the Amazon Inspector delegated administrator for your Organizations organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegatedadminaccounts.with_raw_response.enable_delegated_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnableDelegatedAdminAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableDelegatedAdminAccountErrorBody
```

**Async**

```python
result = await async_client.delegatedadminaccounts.with_raw_response.enable_delegated_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnableDelegatedAdminAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableDelegatedAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DelegatedadminaccountsEnableRequest](amazon_inspector/models/delegatedadminaccounts_enable_request.py) \| [DelegatedadminaccountsEnableRequestDict](amazon_inspector/models/delegatedadminaccounts_enable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[EnableDelegatedAdminAccountResponse](amazon_inspector/models/enable_delegated_admin_account_response.py), [EnableDelegatedAdminAccountErrorBody](amazon_inspector/errors/enable_delegated_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EnableDelegatedAdminAccountResponse](amazon_inspector/models/enable_delegated_admin_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[EnableDelegatedAdminAccountErrorBody](amazon_inspector/errors/enable_delegated_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_delegated_admin_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDelegatedAdminAccountResponse, GetDelegatedAdminAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the Amazon Inspector delegated administrator for your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegatedadminaccounts.with_raw_response.get_delegated_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDelegatedAdminAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDelegatedAdminAccountErrorBody
```

**Async**

```python
result = await async_client.delegatedadminaccounts.with_raw_response.get_delegated_admin_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDelegatedAdminAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDelegatedAdminAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetDelegatedAdminAccountResponse](amazon_inspector/models/get_delegated_admin_account_response.py), [GetDelegatedAdminAccountErrorBody](amazon_inspector/errors/get_delegated_admin_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDelegatedAdminAccountResponse](amazon_inspector/models/get_delegated_admin_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDelegatedAdminAccountErrorBody](amazon_inspector/errors/get_delegated_admin_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_delegated_admin_accounts(*, body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDelegatedAdminAccountsResponse, ListDelegatedAdminAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about the Amazon Inspector delegated administrator of your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.delegatedadminaccounts.with_raw_response.list_delegated_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDelegatedAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDelegatedAdminAccountsErrorBody
```

**Async**

```python
result = await async_client.delegatedadminaccounts.with_raw_response.list_delegated_admin_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDelegatedAdminAccountsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDelegatedAdminAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DelegatedadminaccountsListRequest](amazon_inspector/models/delegatedadminaccounts_list_request.py) \| [DelegatedadminaccountsListRequestDict](amazon_inspector/models/delegatedadminaccounts_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListDelegatedAdminAccountsResponse](amazon_inspector/models/list_delegated_admin_accounts_response.py), [ListDelegatedAdminAccountsErrorBody](amazon_inspector/errors/list_delegated_admin_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDelegatedAdminAccountsResponse](amazon_inspector/models/list_delegated_admin_accounts_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDelegatedAdminAccountsErrorBody](amazon_inspector/errors/list_delegated_admin_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Disable

> Source: [Disable](amazon_inspector/apis/disable.py)

<details>
<summary><code>def disable(*, body: DisableRequest | DisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisableResponse, DisableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an account disables the Amazon Inspector service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.disable.with_raw_response.disable()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableErrorBody
```

**Async**

```python
result = await async_client.disable.with_raw_response.disable()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisableRequest](amazon_inspector/models/disable_request.py) \| [DisableRequestDict](amazon_inspector/models/disable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DisableResponse](amazon_inspector/models/disable_response.py), [DisableErrorBody](amazon_inspector/errors/disable_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisableResponse](amazon_inspector/models/disable_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisableErrorBody](amazon_inspector/errors/disable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ec2Deepinspectionconfiguration

> Source: [Ec2Deepinspectionconfiguration](amazon_inspector/apis/ec2_deepinspectionconfiguration.py)

<details>
<summary><code>def get_ec2_deep_inspection_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEc2DeepInspectionConfigurationResponse, GetEc2DeepInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ec2_deepinspectionconfiguration.with_raw_response.get_ec2_deep_inspection_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEc2DeepInspectionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEc2DeepInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.ec2_deepinspectionconfiguration.with_raw_response.get_ec2_deep_inspection_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEc2DeepInspectionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEc2DeepInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetEc2DeepInspectionConfigurationResponse](amazon_inspector/models/get_ec2_deep_inspection_configuration_response.py), [GetEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/get_ec2_deep_inspection_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEc2DeepInspectionConfigurationResponse](amazon_inspector/models/get_ec2_deep_inspection_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/get_ec2_deep_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ec2_deep_inspection_configuration(*, body: Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEc2DeepInspectionConfigurationResponse, UpdateEc2DeepInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ec2_deepinspectionconfiguration.with_raw_response.update_ec2_deep_inspection_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEc2DeepInspectionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEc2DeepInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.ec2_deepinspectionconfiguration.with_raw_response.update_ec2_deep_inspection_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEc2DeepInspectionConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEc2DeepInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ec2DeepinspectionconfigurationUpdateRequest](amazon_inspector/models/ec2_deepinspectionconfiguration_update_request.py) \| [Ec2DeepinspectionconfigurationUpdateRequestDict](amazon_inspector/models/ec2_deepinspectionconfiguration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateEc2DeepInspectionConfigurationResponse](amazon_inspector/models/update_ec2_deep_inspection_configuration_response.py), [UpdateEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/update_ec2_deep_inspection_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEc2DeepInspectionConfigurationResponse](amazon_inspector/models/update_ec2_deep_inspection_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/update_ec2_deep_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_org_ec2_deep_inspection_configuration(*, body: Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateOrgEc2DeepInspectionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Amazon Inspector deep inspection custom paths for your organization. You must be an Amazon Inspector delegated administrator to use this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ec2_deepinspectionconfiguration.with_raw_response.update_org_ec2_deep_inspection_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrgEc2DeepInspectionConfigurationErrorBody
```

**Async**

```python
result = await async_client.ec2_deepinspectionconfiguration.with_raw_response.update_org_ec2_deep_inspection_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrgEc2DeepInspectionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ec2DeepinspectionconfigurationOrgUpdateRequest](amazon_inspector/models/ec2_deepinspectionconfiguration_org_update_request.py) \| [Ec2DeepinspectionconfigurationOrgUpdateRequestDict](amazon_inspector/models/ec2_deepinspectionconfiguration_org_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateOrgEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/update_org_ec2_deep_inspection_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateOrgEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/update_org_ec2_deep_inspection_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ec2Deepinspectionstatus

> Source: [Ec2Deepinspectionstatus](amazon_inspector/apis/ec2_deepinspectionstatus.py)

<details>
<summary><code>def batch_get_member_ec2_deep_inspection_status(*, body: Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetMemberEc2DeepInspectionStatusResponse, BatchGetMemberEc2DeepInspectionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ec2_deepinspectionstatus.with_raw_response.batch_get_member_ec2_deep_inspection_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetMemberEc2DeepInspectionStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMemberEc2DeepInspectionStatusErrorBody
```

**Async**

```python
result = await async_client.ec2_deepinspectionstatus.with_raw_response.batch_get_member_ec2_deep_inspection_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetMemberEc2DeepInspectionStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMemberEc2DeepInspectionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ec2DeepinspectionstatusMemberBatchGetRequest](amazon_inspector/models/ec2_deepinspectionstatus_member_batch_get_request.py) \| [Ec2DeepinspectionstatusMemberBatchGetRequestDict](amazon_inspector/models/ec2_deepinspectionstatus_member_batch_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchGetMemberEc2DeepInspectionStatusResponse](amazon_inspector/models/batch_get_member_ec2_deep_inspection_status_response.py), [BatchGetMemberEc2DeepInspectionStatusErrorBody](amazon_inspector/errors/batch_get_member_ec2_deep_inspection_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetMemberEc2DeepInspectionStatusResponse](amazon_inspector/models/batch_get_member_ec2_deep_inspection_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetMemberEc2DeepInspectionStatusErrorBody](amazon_inspector/errors/batch_get_member_ec2_deep_inspection_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_member_ec2_deep_inspection_status(*, body: Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchUpdateMemberEc2DeepInspectionStatusResponse, BatchUpdateMemberEc2DeepInspectionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ec2_deepinspectionstatus.with_raw_response.batch_update_member_ec2_deep_inspection_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateMemberEc2DeepInspectionStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateMemberEc2DeepInspectionStatusErrorBody
```

**Async**

```python
result = await async_client.ec2_deepinspectionstatus.with_raw_response.batch_update_member_ec2_deep_inspection_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchUpdateMemberEc2DeepInspectionStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateMemberEc2DeepInspectionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Ec2DeepinspectionstatusMemberBatchUpdateRequest](amazon_inspector/models/ec2_deepinspectionstatus_member_batch_update_request.py) \| [Ec2DeepinspectionstatusMemberBatchUpdateRequestDict](amazon_inspector/models/ec2_deepinspectionstatus_member_batch_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchUpdateMemberEc2DeepInspectionStatusResponse](amazon_inspector/models/batch_update_member_ec2_deep_inspection_status_response.py), [BatchUpdateMemberEc2DeepInspectionStatusErrorBody](amazon_inspector/errors/batch_update_member_ec2_deep_inspection_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchUpdateMemberEc2DeepInspectionStatusResponse](amazon_inspector/models/batch_update_member_ec2_deep_inspection_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchUpdateMemberEc2DeepInspectionStatusErrorBody](amazon_inspector/errors/batch_update_member_ec2_deep_inspection_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Enable

> Source: [Enable](amazon_inspector/apis/enable.py)

<details>
<summary><code>def enable(*, body: EnableRequest | EnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EnableResponse, EnableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables Amazon Inspector scans for one or more Amazon Web Services accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.enable.with_raw_response.enable()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableErrorBody
```

**Async**

```python
result = await async_client.enable.with_raw_response.enable()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EnableRequest](amazon_inspector/models/enable_request.py) \| [EnableRequestDict](amazon_inspector/models/enable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[EnableResponse](amazon_inspector/models/enable_response.py), [EnableErrorBody](amazon_inspector/errors/enable_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EnableResponse](amazon_inspector/models/enable_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[EnableErrorBody](amazon_inspector/errors/enable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Encryptionkey

> Source: [Encryptionkey](amazon_inspector/apis/encryptionkey.py)

<details>
<summary><code>def get_encryption_key(scan_type: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEncryptionKeyResponse, GetEncryptionKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an encryption key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.encryptionkey.with_raw_response.get_encryption_key("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEncryptionKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEncryptionKeyErrorBody
```

**Async**

```python
result = await async_client.encryptionkey.with_raw_response.get_encryption_key(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEncryptionKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEncryptionKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scan_type</code> | <code>str</code> | The scan type the key encrypts. |
| <code>resource_type</code> | <code>str</code> | The resource type the key encrypts. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetEncryptionKeyResponse](amazon_inspector/models/get_encryption_key_response.py), [GetEncryptionKeyErrorBody](amazon_inspector/errors/get_encryption_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEncryptionKeyResponse](amazon_inspector/models/get_encryption_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEncryptionKeyErrorBody](amazon_inspector/errors/get_encryption_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_encryption_key(*, body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ResetEncryptionKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets an encryption key. After the key is reset your resources will be encrypted by an Amazon Web Services owned key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.encryptionkey.with_raw_response.reset_encryption_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetEncryptionKeyErrorBody
```

**Async**

```python
result = await async_client.encryptionkey.with_raw_response.reset_encryption_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetEncryptionKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EncryptionkeyResetRequest](amazon_inspector/models/encryptionkey_reset_request.py) \| [EncryptionkeyResetRequestDict](amazon_inspector/models/encryptionkey_reset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [ResetEncryptionKeyErrorBody](amazon_inspector/errors/reset_encryption_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ResetEncryptionKeyErrorBody](amazon_inspector/errors/reset_encryption_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_encryption_key(*, body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateEncryptionKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an encryption key. A ResourceNotFoundException means that an Amazon Web Services owned key is being used for encryption.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.encryptionkey.with_raw_response.update_encryption_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEncryptionKeyErrorBody
```

**Async**

```python
result = await async_client.encryptionkey.with_raw_response.update_encryption_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEncryptionKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EncryptionkeyUpdateRequest](amazon_inspector/models/encryptionkey_update_request.py) \| [EncryptionkeyUpdateRequestDict](amazon_inspector/models/encryptionkey_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateEncryptionKeyErrorBody](amazon_inspector/errors/update_encryption_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEncryptionKeyErrorBody](amazon_inspector/errors/update_encryption_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Filters

> Source: [Filters](amazon_inspector/apis/filters.py)

<details>
<summary><code>def create_filter(*, body: FiltersCreateRequest | FiltersCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFilterResponse, CreateFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a filter resource using specified filter criteria. When the filter action is set to SUPPRESS this action creates a suppression rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.create_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.create_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FiltersCreateRequest](amazon_inspector/models/filters_create_request.py) \| [FiltersCreateRequestDict](amazon_inspector/models/filters_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateFilterResponse](amazon_inspector/models/create_filter_response.py), [CreateFilterErrorBody](amazon_inspector/errors/create_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFilterResponse](amazon_inspector/models/create_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFilterErrorBody](amazon_inspector/errors/create_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_inspector/models/bad_request_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_inspector/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_filter(*, body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteFilterResponse, DeleteFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a filter resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.delete_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.delete_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FiltersDeleteRequest](amazon_inspector/models/filters_delete_request.py) \| [FiltersDeleteRequestDict](amazon_inspector/models/filters_delete_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DeleteFilterResponse](amazon_inspector/models/delete_filter_response.py), [DeleteFilterErrorBody](amazon_inspector/errors/delete_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteFilterResponse](amazon_inspector/models/delete_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFilterErrorBody](amazon_inspector/errors/delete_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_filters(*, body: FiltersListRequest | FiltersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFiltersResponse, ListFiltersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the filters associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.list_filters()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFiltersErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.list_filters()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFiltersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFiltersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FiltersListRequest](amazon_inspector/models/filters_list_request.py) \| [FiltersListRequestDict](amazon_inspector/models/filters_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListFiltersResponse](amazon_inspector/models/list_filters_response.py), [ListFiltersErrorBody](amazon_inspector/errors/list_filters_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFiltersResponse](amazon_inspector/models/list_filters_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFiltersErrorBody](amazon_inspector/errors/list_filters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_filter(*, body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies the action that is to be applied to the findings that match the filter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.update_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.update_filter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFilterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FiltersUpdateRequest](amazon_inspector/models/filters_update_request.py) \| [FiltersUpdateRequestDict](amazon_inspector/models/filters_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateFilterResponse](amazon_inspector/models/update_filter_response.py), [UpdateFilterErrorBody](amazon_inspector/errors/update_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateFilterResponse](amazon_inspector/models/update_filter_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFilterErrorBody](amazon_inspector/errors/update_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Findings

> Source: [Findings](amazon_inspector/apis/findings.py)

<details>
<summary><code>def batch_get_finding_details(*, body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetFindingDetailsResponse, BatchGetFindingDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets vulnerability details for findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.batch_get_finding_details(
    body=FindingsDetailsBatchGetRequest(
        finding_arns=[
            "arn:aws:inspector2:eu-west-1:123456789012:finding/78b88cc9aa1d78b6e14fde90d774dde7",
            "arn:aws:inspector2:eu-west-1:111111111111:finding/78b88cc9aa1d78b6e14fde90d874dde7",
        ],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetFindingDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetFindingDetailsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.batch_get_finding_details(
    body=FindingsDetailsBatchGetRequest(
        finding_arns=[
            "arn:aws:inspector2:eu-west-1:123456789012:finding/78b88cc9aa1d78b6e14fde90d774dde7",
            "arn:aws:inspector2:eu-west-1:111111111111:finding/78b88cc9aa1d78b6e14fde90d874dde7",
        ],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetFindingDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetFindingDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsDetailsBatchGetRequest](amazon_inspector/models/findings_details_batch_get_request.py) \| [FindingsDetailsBatchGetRequestDict](amazon_inspector/models/findings_details_batch_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchGetFindingDetailsResponse](amazon_inspector/models/batch_get_finding_details_response.py), [BatchGetFindingDetailsErrorBody](amazon_inspector/errors/batch_get_finding_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetFindingDetailsResponse](amazon_inspector/models/batch_get_finding_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetFindingDetailsErrorBody](amazon_inspector/errors/batch_get_finding_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_findings(x_amz_target: XAmzTargetInspector2FindingsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the findings that are specified by the ARNs of the findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.describe_findings(
    XAmzTargetInspector2FindingsApi.INSPECTOR_SERVICE_DESCRIBE_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFindingsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.describe_findings(
    XAmzTargetInspector2FindingsApi.INSPECTOR_SERVICE_DESCRIBE_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInspector2FindingsApiOrStr](amazon_inspector/models/enums/x_amz_target_inspector2_findings_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeFindingsErrorBody](amazon_inspector/errors/describe_findings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFindingsErrorBody](amazon_inspector/errors/describe_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings_report_status(*, body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of a findings report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.get_findings_report_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsReportStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsReportStatusErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.get_findings_report_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsReportStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsReportStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReportingStatusGetRequest](amazon_inspector/models/reporting_status_get_request.py) \| [ReportingStatusGetRequestDict](amazon_inspector/models/reporting_status_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetFindingsReportStatusResponse](amazon_inspector/models/get_findings_report_status_response.py), [GetFindingsReportStatusErrorBody](amazon_inspector/errors/get_findings_report_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsReportStatusResponse](amazon_inspector/models/get_findings_report_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsReportStatusErrorBody](amazon_inspector/errors/get_findings_report_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_finding_aggregations(*, body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingAggregationsResponse, ListFindingAggregationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists aggregated finding data for your environment based on specific criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.list_finding_aggregations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingAggregationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingAggregationsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.list_finding_aggregations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingAggregationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingAggregationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsAggregationListRequest](amazon_inspector/models/findings_aggregation_list_request.py) \| [FindingsAggregationListRequestDict](amazon_inspector/models/findings_aggregation_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListFindingAggregationsResponse](amazon_inspector/models/list_finding_aggregations_response.py), [ListFindingAggregationsErrorBody](amazon_inspector/errors/list_finding_aggregations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingAggregationsResponse](amazon_inspector/models/list_finding_aggregations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingAggregationsErrorBody](amazon_inspector/errors/list_finding_aggregations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings(*, body: FindingsListRequest | FindingsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists findings for your environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.list_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.list_findings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FindingsListRequest](amazon_inspector/models/findings_list_request.py) \| [FindingsListRequestDict](amazon_inspector/models/findings_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListFindingsResponse](amazon_inspector/models/list_findings_response.py), [ListFindingsErrorBody](amazon_inspector/errors/list_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFindingsResponse](amazon_inspector/models/list_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFindingsErrorBody](amazon_inspector/errors/list_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_findings_inspector2_findings_api(x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFindingsInspector2FindingsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists findings that are generated by the assessment runs that are specified by the ARNs of the assessment runs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.findings.with_raw_response.list_findings_inspector2_findings_api(
    XAmzTargetListFindings.INSPECTOR_SERVICE_LIST_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsInspector2FindingsApiErrorBody
```

**Async**

```python
result = await async_client.findings.with_raw_response.list_findings_inspector2_findings_api(
    XAmzTargetListFindings.INSPECTOR_SERVICE_LIST_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFindingsInspector2FindingsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFindingsOrStr](amazon_inspector/models/enums/x_amz_target_list_findings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListFindingsInspector2FindingsApiErrorBody](amazon_inspector/errors/list_findings_inspector2_findings_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFindingsInspector2FindingsApiErrorBody](amazon_inspector/errors/list_findings_inspector2_findings_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FreetrialinfoApi

> Source: [FreetrialinfoApi](amazon_inspector/apis/freetrialinfo_api.py)

<details>
<summary><code>def batch_get_free_trial_info(*, body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetFreeTrialInfoResponse, BatchGetFreeTrialInfoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets free trial status for multiple Amazon Web Services accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.freetrialinfo_api.with_raw_response.batch_get_free_trial_info()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetFreeTrialInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetFreeTrialInfoErrorBody
```

**Async**

```python
result = await async_client.freetrialinfo_api.with_raw_response.batch_get_free_trial_info()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetFreeTrialInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetFreeTrialInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FreetrialinfoBatchgetRequest](amazon_inspector/models/freetrialinfo_batchget_request.py) \| [FreetrialinfoBatchgetRequestDict](amazon_inspector/models/freetrialinfo_batchget_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchGetFreeTrialInfoResponse](amazon_inspector/models/batch_get_free_trial_info_response.py), [BatchGetFreeTrialInfoErrorBody](amazon_inspector/errors/batch_get_free_trial_info_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetFreeTrialInfoResponse](amazon_inspector/models/batch_get_free_trial_info_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetFreeTrialInfoErrorBody](amazon_inspector/errors/batch_get_free_trial_info_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Members

> Source: [Members](amazon_inspector/apis/members.py)

<details>
<summary><code>def associate_member(*, body: MembersAssociateRequest | MembersAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateMemberResponse, AssociateMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. An HTTP 200 response indicates the association was successfully started, but doesn’t indicate whether it was completed. You can check if the association completed by using ListMembers for multiple accounts or GetMembers for a single account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.associate_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.associate_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembersAssociateRequest](amazon_inspector/models/members_associate_request.py) \| [MembersAssociateRequestDict](amazon_inspector/models/members_associate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[AssociateMemberResponse](amazon_inspector/models/associate_member_response.py), [AssociateMemberErrorBody](amazon_inspector/errors/associate_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateMemberResponse](amazon_inspector/models/associate_member_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateMemberErrorBody](amazon_inspector/errors/associate_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_inspector/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_member(*, body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateMemberResponse, DisassociateMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a member account from an Amazon Inspector delegated administrator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.disassociate_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.disassociate_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembersDisassociateRequest](amazon_inspector/models/members_disassociate_request.py) \| [MembersDisassociateRequestDict](amazon_inspector/models/members_disassociate_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DisassociateMemberResponse](amazon_inspector/models/disassociate_member_response.py), [DisassociateMemberErrorBody](amazon_inspector/errors/disassociate_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateMemberResponse](amazon_inspector/models/disassociate_member_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateMemberErrorBody](amazon_inspector/errors/disassociate_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_member(*, body: MembersGetRequest | MembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMemberResponse, GetMemberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets member information for your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.get_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.get_member()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMemberResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembersGetRequest](amazon_inspector/models/members_get_request.py) \| [MembersGetRequestDict](amazon_inspector/models/members_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetMemberResponse](amazon_inspector/models/get_member_response.py), [GetMemberErrorBody](amazon_inspector/errors/get_member_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMemberResponse](amazon_inspector/models/get_member_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMemberErrorBody](amazon_inspector/errors/get_member_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members(*, body: MembersListRequest | MembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMembersResponse, ListMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List members associated with the Amazon Inspector delegated administrator for your organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.members.with_raw_response.list_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

**Async**

```python
result = await async_client.members.with_raw_response.list_members()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMembersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MembersListRequest](amazon_inspector/models/members_list_request.py) \| [MembersListRequestDict](amazon_inspector/models/members_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListMembersResponse](amazon_inspector/models/list_members_response.py), [ListMembersErrorBody](amazon_inspector/errors/list_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMembersResponse](amazon_inspector/models/list_members_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMembersErrorBody](amazon_inspector/errors/list_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ondemand

> Source: [Ondemand](amazon_inspector/apis/ondemand.py)

<details>
<summary><code>def get_on_demand_scan_status(*, body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetOnDemandScanStatusResponse, GetOnDemandScanStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status of a specific on-demand scan for a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ondemand.with_raw_response.get_on_demand_scan_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOnDemandScanStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOnDemandScanStatusErrorBody
```

**Async**

```python
result = await async_client.ondemand.with_raw_response.get_on_demand_scan_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOnDemandScanStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOnDemandScanStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OndemandScanStatusRequest](amazon_inspector/models/ondemand_scan_status_request.py) \| [OndemandScanStatusRequestDict](amazon_inspector/models/ondemand_scan_status_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetOnDemandScanStatusResponse](amazon_inspector/models/get_on_demand_scan_status_response.py), [GetOnDemandScanStatusErrorBody](amazon_inspector/errors/get_on_demand_scan_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetOnDemandScanStatusResponse](amazon_inspector/models/get_on_demand_scan_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetOnDemandScanStatusErrorBody](amazon_inspector/errors/get_on_demand_scan_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_on_demand_scans(*, body: OndemandScansRequest | OndemandScansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOnDemandScansResponse, ListOnDemandScansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the on-demand scans for a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ondemand.with_raw_response.list_on_demand_scans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOnDemandScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOnDemandScansErrorBody
```

**Async**

```python
result = await async_client.ondemand.with_raw_response.list_on_demand_scans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOnDemandScansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOnDemandScansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OndemandScansRequest](amazon_inspector/models/ondemand_scans_request.py) \| [OndemandScansRequestDict](amazon_inspector/models/ondemand_scans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListOnDemandScansResponse](amazon_inspector/models/list_on_demand_scans_response.py), [ListOnDemandScansErrorBody](amazon_inspector/errors/list_on_demand_scans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOnDemandScansResponse](amazon_inspector/models/list_on_demand_scans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOnDemandScansErrorBody](amazon_inspector/errors/list_on_demand_scans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_on_demand_scan(*, body: OndemandScanRequest | OndemandScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartOnDemandScanResponse, StartOnDemandScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ondemand.with_raw_response.start_on_demand_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartOnDemandScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOnDemandScanErrorBody
```

**Async**

```python
result = await async_client.ondemand.with_raw_response.start_on_demand_scan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartOnDemandScanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOnDemandScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OndemandScanRequest](amazon_inspector/models/ondemand_scan_request.py) \| [OndemandScanRequestDict](amazon_inspector/models/ondemand_scan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[StartOnDemandScanResponse](amazon_inspector/models/start_on_demand_scan_response.py), [StartOnDemandScanErrorBody](amazon_inspector/errors/start_on_demand_scan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartOnDemandScanResponse](amazon_inspector/models/start_on_demand_scan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartOnDemandScanErrorBody](amazon_inspector/errors/start_on_demand_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_inspector/apis/operations.py)

<details>
<summary><code>def add_attributes_to_findings(x_amz_target: XAmzTargetAddAttributesToFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddAttributesToFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns attributes (key and value pairs) to the findings that are specified by the ARNs of the findings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_attributes_to_findings(
    XAmzTargetAddAttributesToFindings.INSPECTOR_SERVICE_ADD_ATTRIBUTES_TO_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAttributesToFindingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_attributes_to_findings(
    XAmzTargetAddAttributesToFindings.INSPECTOR_SERVICE_ADD_ATTRIBUTES_TO_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAttributesToFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddAttributesToFindingsOrStr](amazon_inspector/models/enums/x_amz_target_add_attributes_to_findings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [AddAttributesToFindingsErrorBody](amazon_inspector/errors/add_attributes_to_findings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddAttributesToFindingsErrorBody](amazon_inspector/errors/add_attributes_to_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_exclusions_preview(x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateExclusionsPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the generation of an exclusions preview for the specified assessment template. The exclusions preview lists the potential exclusions (ExclusionPreview) that Inspector can detect before it runs the assessment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_exclusions_preview(
    XAmzTargetCreateExclusionsPreview.INSPECTOR_SERVICE_CREATE_EXCLUSIONS_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExclusionsPreviewErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_exclusions_preview(
    XAmzTargetCreateExclusionsPreview.INSPECTOR_SERVICE_CREATE_EXCLUSIONS_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExclusionsPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateExclusionsPreviewOrStr](amazon_inspector/models/enums/x_amz_target_create_exclusions_preview.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [CreateExclusionsPreviewErrorBody](amazon_inspector/errors/create_exclusions_preview_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateExclusionsPreviewErrorBody](amazon_inspector/errors/create_exclusions_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_resource_group(x_amz_target: XAmzTargetCreateResourceGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateResourceGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a resource group using the specified set of tags (key and value pairs) that are used to select the EC2 instances to be included in an Amazon Inspector assessment target. The created resource group is then used to create an Amazon Inspector assessment target. For more information, see CreateAssessmentTarget.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_resource_group(
    XAmzTargetCreateResourceGroup.INSPECTOR_SERVICE_CREATE_RESOURCE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_resource_group(
    XAmzTargetCreateResourceGroup.INSPECTOR_SERVICE_CREATE_RESOURCE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateResourceGroupOrStr](amazon_inspector/models/enums/x_amz_target_create_resource_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [CreateResourceGroupErrorBody](amazon_inspector/errors/create_resource_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateResourceGroupErrorBody](amazon_inspector/errors/create_resource_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cross_account_access_role(x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCrossAccountAccessRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the IAM role that enables Amazon Inspector to access your AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_cross_account_access_role(
    XAmzTargetDescribeCrossAccountAccessRole.INSPECTOR_SERVICE_DESCRIBE_CROSS_ACCOUNT_ACCESS_ROLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCrossAccountAccessRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_cross_account_access_role(
    XAmzTargetDescribeCrossAccountAccessRole.INSPECTOR_SERVICE_DESCRIBE_CROSS_ACCOUNT_ACCESS_ROLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCrossAccountAccessRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeCrossAccountAccessRoleOrStr](amazon_inspector/models/enums/x_amz_target_describe_cross_account_access_role.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeCrossAccountAccessRoleErrorBody](amazon_inspector/errors/describe_cross_account_access_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCrossAccountAccessRoleErrorBody](amazon_inspector/errors/describe_cross_account_access_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_exclusions(x_amz_target: XAmzTargetDescribeExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeExclusionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the exclusions that are specified by the exclusions' ARNs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_exclusions(
    XAmzTargetDescribeExclusions.INSPECTOR_SERVICE_DESCRIBE_EXCLUSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExclusionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_exclusions(
    XAmzTargetDescribeExclusions.INSPECTOR_SERVICE_DESCRIBE_EXCLUSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExclusionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeExclusionsOrStr](amazon_inspector/models/enums/x_amz_target_describe_exclusions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeExclusionsErrorBody](amazon_inspector/errors/describe_exclusions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeExclusionsErrorBody](amazon_inspector/errors/describe_exclusions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_resource_groups(x_amz_target: XAmzTargetDescribeResourceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeResourceGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the resource groups that are specified by the ARNs of the resource groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_resource_groups(
    XAmzTargetDescribeResourceGroups.INSPECTOR_SERVICE_DESCRIBE_RESOURCE_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourceGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_resource_groups(
    XAmzTargetDescribeResourceGroups.INSPECTOR_SERVICE_DESCRIBE_RESOURCE_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourceGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeResourceGroupsOrStr](amazon_inspector/models/enums/x_amz_target_describe_resource_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeResourceGroupsErrorBody](amazon_inspector/errors/describe_resource_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeResourceGroupsErrorBody](amazon_inspector/errors/describe_resource_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rules_packages(x_amz_target: XAmzTargetDescribeRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRulesPackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the rules packages that are specified by the ARNs of the rules packages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_rules_packages(
    XAmzTargetDescribeRulesPackages.INSPECTOR_SERVICE_DESCRIBE_RULES_PACKAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRulesPackagesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_rules_packages(
    XAmzTargetDescribeRulesPackages.INSPECTOR_SERVICE_DESCRIBE_RULES_PACKAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRulesPackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRulesPackagesOrStr](amazon_inspector/models/enums/x_amz_target_describe_rules_packages.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [DescribeRulesPackagesErrorBody](amazon_inspector/errors/describe_rules_packages_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRulesPackagesErrorBody](amazon_inspector/errors/describe_rules_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_assessment_report(x_amz_target: XAmzTargetGetAssessmentReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAssessmentReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Produces an assessment report that includes detailed and comprehensive results of a specified assessment run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_assessment_report(
    XAmzTargetGetAssessmentReport.INSPECTOR_SERVICE_GET_ASSESSMENT_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssessmentReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_assessment_report(
    XAmzTargetGetAssessmentReport.INSPECTOR_SERVICE_GET_ASSESSMENT_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssessmentReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAssessmentReportOrStr](amazon_inspector/models/enums/x_amz_target_get_assessment_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [GetAssessmentReportErrorBody](amazon_inspector/errors/get_assessment_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAssessmentReportErrorBody](amazon_inspector/errors/get_assessment_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_clusters_for_image(*, body: ClusterGetRequest | ClusterGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetClustersForImageResponse, GetClustersForImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of clusters and metadata associated with an image.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_clusters_for_image()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClustersForImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClustersForImageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_clusters_for_image()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetClustersForImageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClustersForImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClusterGetRequest](amazon_inspector/models/cluster_get_request.py) \| [ClusterGetRequestDict](amazon_inspector/models/cluster_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetClustersForImageResponse](amazon_inspector/models/get_clusters_for_image_response.py), [GetClustersForImageErrorBody](amazon_inspector/errors/get_clusters_for_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetClustersForImageResponse](amazon_inspector/models/get_clusters_for_image_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetClustersForImageErrorBody](amazon_inspector/errors/get_clusters_for_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_exclusions_preview(x_amz_target: XAmzTargetGetExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetExclusionsPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the exclusions preview (a list of ExclusionPreview objects) specified by the preview token. You can obtain the preview token by running the CreateExclusionsPreview API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_exclusions_preview(
    XAmzTargetGetExclusionsPreview.INSPECTOR_SERVICE_GET_EXCLUSIONS_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExclusionsPreviewErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_exclusions_preview(
    XAmzTargetGetExclusionsPreview.INSPECTOR_SERVICE_GET_EXCLUSIONS_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExclusionsPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetExclusionsPreviewOrStr](amazon_inspector/models/enums/x_amz_target_get_exclusions_preview.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [GetExclusionsPreviewErrorBody](amazon_inspector/errors/get_exclusions_preview_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetExclusionsPreviewErrorBody](amazon_inspector/errors/get_exclusions_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_telemetry_metadata(x_amz_target: XAmzTargetGetTelemetryMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTelemetryMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Information about the data that is collected for the specified assessment run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_telemetry_metadata(
    XAmzTargetGetTelemetryMetadata.INSPECTOR_SERVICE_GET_TELEMETRY_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTelemetryMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_telemetry_metadata(
    XAmzTargetGetTelemetryMetadata.INSPECTOR_SERVICE_GET_TELEMETRY_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTelemetryMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTelemetryMetadataOrStr](amazon_inspector/models/enums/x_amz_target_get_telemetry_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [GetTelemetryMetadataErrorBody](amazon_inspector/errors/get_telemetry_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTelemetryMetadataErrorBody](amazon_inspector/errors/get_telemetry_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_assessment_run_agents(x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAssessmentRunAgentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the agents of the assessment runs that are specified by the ARNs of the assessment runs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_assessment_run_agents(
    XAmzTargetListAssessmentRunAgents.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUN_AGENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentRunAgentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_assessment_run_agents(
    XAmzTargetListAssessmentRunAgents.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUN_AGENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssessmentRunAgentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssessmentRunAgentsOrStr](amazon_inspector/models/enums/x_amz_target_list_assessment_run_agents.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListAssessmentRunAgentsErrorBody](amazon_inspector/errors/list_assessment_run_agents_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAssessmentRunAgentsErrorBody](amazon_inspector/errors/list_assessment_run_agents_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connector_scan_configurations(*, body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectorScanConfigurationsResponse, ListConnectorScanConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists scan configurations for Amazon Web Services Config connectors. Results are paginated. Use the nextToken parameter to retrieve the next page of results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_connector_scan_configurations(
    body=ConnectorscanconfigurationsListRequest(
        aws_config_connector_arns=[
            "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
        ],
        max_results=10,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorScanConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorScanConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_connector_scan_configurations(
    body=ConnectorscanconfigurationsListRequest(
        aws_config_connector_arns=[
            "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
        ],
        max_results=10,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorScanConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorScanConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectorscanconfigurationsListRequest](amazon_inspector/models/connectorscanconfigurations_list_request.py) \| [ConnectorscanconfigurationsListRequestDict](amazon_inspector/models/connectorscanconfigurations_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListConnectorScanConfigurationsResponse](amazon_inspector/models/list_connector_scan_configurations_response.py), [ListConnectorScanConfigurationsErrorBody](amazon_inspector/errors/list_connector_scan_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectorScanConfigurationsResponse](amazon_inspector/models/list_connector_scan_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectorScanConfigurationsErrorBody](amazon_inspector/errors/list_connector_scan_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_subscriptions(x_amz_target: XAmzTargetListEventSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEventSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the event subscriptions for the assessment template that is specified by the ARN of the assessment template. For more information, see SubscribeToEvent and UnsubscribeFromEvent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_event_subscriptions(
    XAmzTargetListEventSubscriptions.INSPECTOR_SERVICE_LIST_EVENT_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_event_subscriptions(
    XAmzTargetListEventSubscriptions.INSPECTOR_SERVICE_LIST_EVENT_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEventSubscriptionsOrStr](amazon_inspector/models/enums/x_amz_target_list_event_subscriptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListEventSubscriptionsErrorBody](amazon_inspector/errors/list_event_subscriptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEventSubscriptionsErrorBody](amazon_inspector/errors/list_event_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_exclusions(x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExclusionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List exclusions that are generated by the assessment run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_exclusions(XAmzTargetListExclusions.INSPECTOR_SERVICE_LIST_EXCLUSIONS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExclusionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_exclusions(
    XAmzTargetListExclusions.INSPECTOR_SERVICE_LIST_EXCLUSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExclusionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExclusionsOrStr](amazon_inspector/models/enums/x_amz_target_list_exclusions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListExclusionsErrorBody](amazon_inspector/errors/list_exclusions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExclusionsErrorBody](amazon_inspector/errors/list_exclusions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rules_packages(x_amz_target: XAmzTargetListRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRulesPackagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all available Amazon Inspector rules packages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_rules_packages(
    XAmzTargetListRulesPackages.INSPECTOR_SERVICE_LIST_RULES_PACKAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRulesPackagesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_rules_packages(
    XAmzTargetListRulesPackages.INSPECTOR_SERVICE_LIST_RULES_PACKAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRulesPackagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRulesPackagesOrStr](amazon_inspector/models/enums/x_amz_target_list_rules_packages.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListRulesPackagesErrorBody](amazon_inspector/errors/list_rules_packages_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRulesPackagesErrorBody](amazon_inspector/errors/list_rules_packages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def preview_agents(x_amz_target: XAmzTargetInspector2OperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PreviewAgentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Previews the agents installed on the EC2 instances that are part of the specified assessment target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.preview_agents(
    XAmzTargetInspector2OperationsApi.INSPECTOR_SERVICE_PREVIEW_AGENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewAgentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.preview_agents(
    XAmzTargetInspector2OperationsApi.INSPECTOR_SERVICE_PREVIEW_AGENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PreviewAgentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInspector2OperationsApiOrStr](amazon_inspector/models/enums/x_amz_target_inspector2_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [PreviewAgentsErrorBody](amazon_inspector/errors/preview_agents_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PreviewAgentsErrorBody](amazon_inspector/errors/preview_agents_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_cross_account_access_role(x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterCrossAccountAccessRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers the IAM role that grants Amazon Inspector access to AWS Services needed to perform security assessments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.register_cross_account_access_role(
    XAmzTargetRegisterCrossAccountAccessRole.INSPECTOR_SERVICE_REGISTER_CROSS_ACCOUNT_ACCESS_ROLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCrossAccountAccessRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.register_cross_account_access_role(
    XAmzTargetRegisterCrossAccountAccessRole.INSPECTOR_SERVICE_REGISTER_CROSS_ACCOUNT_ACCESS_ROLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCrossAccountAccessRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterCrossAccountAccessRoleOrStr](amazon_inspector/models/enums/x_amz_target_register_cross_account_access_role.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [RegisterCrossAccountAccessRoleErrorBody](amazon_inspector/errors/register_cross_account_access_role_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterCrossAccountAccessRoleErrorBody](amazon_inspector/errors/register_cross_account_access_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_attributes_from_findings(x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveAttributesFromFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes entire attributes (key and value pairs) from the findings that are specified by the ARNs of the findings where an attribute with the specified key exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_attributes_from_findings(
    XAmzTargetRemoveAttributesFromFindings.INSPECTOR_SERVICE_REMOVE_ATTRIBUTES_FROM_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveAttributesFromFindingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_attributes_from_findings(
    XAmzTargetRemoveAttributesFromFindings.INSPECTOR_SERVICE_REMOVE_ATTRIBUTES_FROM_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveAttributesFromFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveAttributesFromFindingsOrStr](amazon_inspector/models/enums/x_amz_target_remove_attributes_from_findings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [RemoveAttributesFromFindingsErrorBody](amazon_inspector/errors/remove_attributes_from_findings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveAttributesFromFindingsErrorBody](amazon_inspector/errors/remove_attributes_from_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def scan_sbom(*, body: ScanSbomRequest | ScanSbomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScanSbomResponse, ScanSbomErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Scans a provided CycloneDX 1.5 SBOM and reports on any vulnerabilities discovered in that SBOM. You can generate compatible SBOMs for your resources using the Amazon Inspector SBOM generator. The output of this action reports NVD and CVSS scores when NVD and CVSS scores are available. Because the output reports both scores, you might notice a discrepency between them. However, you can triage the severity of either score depending on the vendor of your choosing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.scan_sbom(
    body=ScanSbomRequest(
        sbom={
            "bomFormat": "CycloneDX",
            "specVersion": "1.5",
            "components": [
                {
                    "type": "library",
                    "name": "log4j-core",
                    "purl": "pkg:maven/org.apache.logging.log4j/log4j-core@2.17.0",
                },
            ],
        },
        output_format=OutputFormat.CYCLONE_DX_1_5,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScanSbomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScanSbomErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.scan_sbom(
    body=ScanSbomRequest(
        sbom={
            "bomFormat": "CycloneDX",
            "specVersion": "1.5",
            "components": [
                {
                    "type": "library",
                    "name": "log4j-core",
                    "purl": "pkg:maven/org.apache.logging.log4j/log4j-core@2.17.0",
                },
            ],
        },
        output_format=OutputFormat.CYCLONE_DX_1_5,
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScanSbomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ScanSbomErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ScanSbomRequest](amazon_inspector/models/scan_sbom_request.py) \| [ScanSbomRequestDict](amazon_inspector/models/scan_sbom_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ScanSbomResponse](amazon_inspector/models/scan_sbom_response.py), [ScanSbomErrorBody](amazon_inspector/errors/scan_sbom_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScanSbomResponse](amazon_inspector/models/scan_sbom_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ScanSbomErrorBody](amazon_inspector/errors/scan_sbom_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InspectorScanValidationException](amazon_inspector/models/inspector_scan_validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InspectorScanInternalServerException](amazon_inspector/models/inspector_scan_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def subscribe_to_event(x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SubscribeToEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event to a specified SNS topic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.subscribe_to_event(
    XAmzTargetSubscribeToEvent.INSPECTOR_SERVICE_SUBSCRIBE_TO_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubscribeToEventErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.subscribe_to_event(
    XAmzTargetSubscribeToEvent.INSPECTOR_SERVICE_SUBSCRIBE_TO_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubscribeToEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSubscribeToEventOrStr](amazon_inspector/models/enums/x_amz_target_subscribe_to_event.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [SubscribeToEventErrorBody](amazon_inspector/errors/subscribe_to_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SubscribeToEventErrorBody](amazon_inspector/errors/subscribe_to_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unsubscribe_from_event(x_amz_target: XAmzTargetUnsubscribeFromEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnsubscribeFromEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event to a specified SNS topic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.unsubscribe_from_event(
    XAmzTargetUnsubscribeFromEvent.INSPECTOR_SERVICE_UNSUBSCRIBE_FROM_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnsubscribeFromEventErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.unsubscribe_from_event(
    XAmzTargetUnsubscribeFromEvent.INSPECTOR_SERVICE_UNSUBSCRIBE_FROM_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnsubscribeFromEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnsubscribeFromEventOrStr](amazon_inspector/models/enums/x_amz_target_unsubscribe_from_event.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [UnsubscribeFromEventErrorBody](amazon_inspector/errors/unsubscribe_from_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnsubscribeFromEventErrorBody](amazon_inspector/errors/unsubscribe_from_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connector_scan_configuration(*, body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateConnectorScanConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates scan configuration settings for resources associated with an Amazon Web Services Config connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_connector_scan_configuration(
    body=ConnectorscanconfigurationUpdateRequest(
        aws_config_connector_arn="arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
        scan_configuration=ConnectorScanConfiguration(
            container_image_scanning=ConnectorContainerImageScanConfiguration(
                push_duration="DAYS_30", pull_duration="DAYS_14"
            ),
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorScanConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_connector_scan_configuration(
    body=ConnectorscanconfigurationUpdateRequest(
        aws_config_connector_arn="arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
        scan_configuration=ConnectorScanConfiguration(
            container_image_scanning=ConnectorContainerImageScanConfiguration(
                push_duration="DAYS_30", pull_duration="DAYS_14"
            ),
        ),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorScanConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ConnectorscanconfigurationUpdateRequest](amazon_inspector/models/connectorscanconfiguration_update_request.py) \| [ConnectorscanconfigurationUpdateRequestDict](amazon_inspector/models/connectorscanconfiguration_update_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateConnectorScanConfigurationErrorBody](amazon_inspector/errors/update_connector_scan_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectorScanConfigurationErrorBody](amazon_inspector/errors/update_connector_scan_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_inspector/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OrganizationConfiguration

> Source: [OrganizationConfiguration](amazon_inspector/apis/organization_configuration.py)

<details>
<summary><code>def describe_organization_configuration(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe Amazon Inspector configuration settings for an Amazon Web Services organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.organization_configuration.with_raw_response.describe_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.organization_configuration.with_raw_response.describe_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DescribeOrganizationConfigurationResponse](amazon_inspector/models/describe_organization_configuration_response.py), [DescribeOrganizationConfigurationErrorBody](amazon_inspector/errors/describe_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeOrganizationConfigurationResponse](amazon_inspector/models/describe_organization_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeOrganizationConfigurationErrorBody](amazon_inspector/errors/describe_organization_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_organization_configuration(*, body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateOrganizationConfigurationResponse, UpdateOrganizationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configurations for your Amazon Inspector organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.organization_configuration.with_raw_response.update_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
result = await async_client.organization_configuration.with_raw_response.update_organization_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateOrganizationConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrganizationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateOrganizationConfigurationResponse](amazon_inspector/models/update_organization_configuration_response.py) \| [UpdateOrganizationConfigurationResponseDict](amazon_inspector/models/update_organization_configuration_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[UpdateOrganizationConfigurationResponse](amazon_inspector/models/update_organization_configuration_response.py), [UpdateOrganizationConfigurationErrorBody](amazon_inspector/errors/update_organization_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateOrganizationConfigurationResponse](amazon_inspector/models/update_organization_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateOrganizationConfigurationErrorBody](amazon_inspector/errors/update_organization_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Reporting

> Source: [Reporting](amazon_inspector/apis/reporting.py)

<details>
<summary><code>def cancel_findings_report(*, body: ReportingCancelRequest | ReportingCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelFindingsReportResponse, CancelFindingsReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the given findings report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reporting.with_raw_response.cancel_findings_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelFindingsReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelFindingsReportErrorBody
```

**Async**

```python
result = await async_client.reporting.with_raw_response.cancel_findings_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelFindingsReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelFindingsReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReportingCancelRequest](amazon_inspector/models/reporting_cancel_request.py) \| [ReportingCancelRequestDict](amazon_inspector/models/reporting_cancel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CancelFindingsReportResponse](amazon_inspector/models/cancel_findings_report_response.py), [CancelFindingsReportErrorBody](amazon_inspector/errors/cancel_findings_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelFindingsReportResponse](amazon_inspector/models/cancel_findings_report_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelFindingsReportErrorBody](amazon_inspector/errors/cancel_findings_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_findings_report(*, body: ReportingCreateRequest | ReportingCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFindingsReportResponse, CreateFindingsReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a finding report. By default only ACTIVE findings are returned in the report. To see SUPRESSED or CLOSED findings you must specify a value for the findingStatus filter criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reporting.with_raw_response.create_findings_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFindingsReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFindingsReportErrorBody
```

**Async**

```python
result = await async_client.reporting.with_raw_response.create_findings_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFindingsReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFindingsReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReportingCreateRequest](amazon_inspector/models/reporting_create_request.py) \| [ReportingCreateRequestDict](amazon_inspector/models/reporting_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateFindingsReportResponse](amazon_inspector/models/create_findings_report_response.py), [CreateFindingsReportErrorBody](amazon_inspector/errors/create_findings_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFindingsReportResponse](amazon_inspector/models/create_findings_report_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFindingsReportErrorBody](amazon_inspector/errors/create_findings_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_findings_report_status2(*, body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of a findings report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reporting.with_raw_response.get_findings_report_status2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsReportStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsReportStatus2ErrorBody
```

**Async**

```python
result = await async_client.reporting.with_raw_response.get_findings_report_status2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFindingsReportStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFindingsReportStatus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReportingStatusGetRequest](amazon_inspector/models/reporting_status_get_request.py) \| [ReportingStatusGetRequestDict](amazon_inspector/models/reporting_status_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetFindingsReportStatusResponse](amazon_inspector/models/get_findings_report_status_response.py), [GetFindingsReportStatus2ErrorBody](amazon_inspector/errors/get_findings_report_status2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFindingsReportStatusResponse](amazon_inspector/models/get_findings_report_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFindingsReportStatus2ErrorBody](amazon_inspector/errors/get_findings_report_status2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sbomexport

> Source: [Sbomexport](amazon_inspector/apis/sbomexport.py)

<details>
<summary><code>def cancel_sbom_export(*, body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelSbomExportResponse, CancelSbomExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a software bill of materials (SBOM) report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sbomexport.with_raw_response.cancel_sbom_export()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelSbomExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSbomExportErrorBody
```

**Async**

```python
result = await async_client.sbomexport.with_raw_response.cancel_sbom_export()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelSbomExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSbomExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SbomexportCancelRequest](amazon_inspector/models/sbomexport_cancel_request.py) \| [SbomexportCancelRequestDict](amazon_inspector/models/sbomexport_cancel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CancelSbomExportResponse](amazon_inspector/models/cancel_sbom_export_response.py), [CancelSbomExportErrorBody](amazon_inspector/errors/cancel_sbom_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelSbomExportResponse](amazon_inspector/models/cancel_sbom_export_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelSbomExportErrorBody](amazon_inspector/errors/cancel_sbom_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_sbom_export(*, body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSbomExportResponse, CreateSbomExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a software bill of materials (SBOM) report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sbomexport.with_raw_response.create_sbom_export()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSbomExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSbomExportErrorBody
```

**Async**

```python
result = await async_client.sbomexport.with_raw_response.create_sbom_export()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSbomExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSbomExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SbomexportCreateRequest](amazon_inspector/models/sbomexport_create_request.py) \| [SbomexportCreateRequestDict](amazon_inspector/models/sbomexport_create_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[CreateSbomExportResponse](amazon_inspector/models/create_sbom_export_response.py), [CreateSbomExportErrorBody](amazon_inspector/errors/create_sbom_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSbomExportResponse](amazon_inspector/models/create_sbom_export_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSbomExportErrorBody](amazon_inspector/errors/create_sbom_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sbom_export(*, body: SbomexportGetRequest | SbomexportGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSbomExportResponse, GetSbomExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets details of a software bill of materials (SBOM) report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sbomexport.with_raw_response.get_sbom_export()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSbomExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSbomExportErrorBody
```

**Async**

```python
result = await async_client.sbomexport.with_raw_response.get_sbom_export()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSbomExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSbomExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SbomexportGetRequest](amazon_inspector/models/sbomexport_get_request.py) \| [SbomexportGetRequestDict](amazon_inspector/models/sbomexport_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[GetSbomExportResponse](amazon_inspector/models/get_sbom_export_response.py), [GetSbomExportErrorBody](amazon_inspector/errors/get_sbom_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSbomExportResponse](amazon_inspector/models/get_sbom_export_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSbomExportErrorBody](amazon_inspector/errors/get_sbom_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Scanning

> Source: [Scanning](amazon_inspector/apis/scanning.py)

<details>
<summary><code>def disable2(*, body: DisableRequest | DisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisableResponse, Disable2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an account disables the Amazon Inspector service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scanning.with_raw_response.disable2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Disable2ErrorBody
```

**Async**

```python
result = await async_client.scanning.with_raw_response.disable2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Disable2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisableRequest](amazon_inspector/models/disable_request.py) \| [DisableRequestDict](amazon_inspector/models/disable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[DisableResponse](amazon_inspector/models/disable_response.py), [Disable2ErrorBody](amazon_inspector/errors/disable2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisableResponse](amazon_inspector/models/disable_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[Disable2ErrorBody](amazon_inspector/errors/disable2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable2(*, body: EnableRequest | EnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EnableResponse, Enable2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables Amazon Inspector scans for one or more Amazon Web Services accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scanning.with_raw_response.enable2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Enable2ErrorBody
```

**Async**

```python
result = await async_client.scanning.with_raw_response.enable2()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EnableResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Enable2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EnableRequest](amazon_inspector/models/enable_request.py) \| [EnableRequestDict](amazon_inspector/models/enable_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[EnableResponse](amazon_inspector/models/enable_response.py), [Enable2ErrorBody](amazon_inspector/errors/enable2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EnableResponse](amazon_inspector/models/enable_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[Enable2ErrorBody](amazon_inspector/errors/enable2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StatusApi

> Source: [StatusApi](amazon_inspector/apis/status_api.py)

<details>
<summary><code>def batch_get_account_status(*, body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetAccountStatusResponse, BatchGetAccountStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.status_api.with_raw_response.batch_get_account_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetAccountStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetAccountStatusErrorBody
```

**Async**

```python
result = await async_client.status_api.with_raw_response.batch_get_account_status()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetAccountStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetAccountStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StatusBatchGetRequest](amazon_inspector/models/status_batch_get_request.py) \| [StatusBatchGetRequestDict](amazon_inspector/models/status_batch_get_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[BatchGetAccountStatusResponse](amazon_inspector/models/batch_get_account_status_response.py), [BatchGetAccountStatusErrorBody](amazon_inspector/errors/batch_get_account_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetAccountStatusResponse](amazon_inspector/models/batch_get_account_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetAccountStatusErrorBody](amazon_inspector/errors/batch_get_account_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_inspector/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags attached to a given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon resource number (ARN) of the resource to list tags of. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListTagsForResourceResponse](amazon_inspector/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_inspector/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_inspector/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_inspector/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource_inspector2_tags_api(x_amz_target: XAmzTargetInspector2TagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceInspector2TagsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags associated with an assessment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource_inspector2_tags_api(
    XAmzTargetInspector2TagsApi.INSPECTOR_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceInspector2TagsApiErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource_inspector2_tags_api(
    XAmzTargetInspector2TagsApi.INSPECTOR_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceInspector2TagsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInspector2TagsApiOrStr](amazon_inspector/models/enums/x_amz_target_inspector2_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [ListTagsForResourceInspector2TagsApiErrorBody](amazon_inspector/errors/list_tags_for_resource_inspector2_tags_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceInspector2TagsApiErrorBody](amazon_inspector/errors/list_tags_for_resource_inspector2_tags_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_tags_for_resource(x_amz_target: XAmzTargetSetTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets tags (key and value pairs) to the assessment template that is specified by the ARN of the assessment template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.set_tags_for_resource(
    XAmzTargetSetTagsForResource.INSPECTOR_SERVICE_SET_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.set_tags_for_resource(
    XAmzTargetSetTagsForResource.INSPECTOR_SERVICE_SET_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetTagsForResourceOrStr](amazon_inspector/models/enums/x_amz_target_set_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;None, [SetTagsForResourceErrorBody](amazon_inspector/errors/set_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetTagsForResourceErrorBody](amazon_inspector/errors/set_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500, 503 | <code>[RawError](amazon_inspector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to apply a tag to. |
| <code>body</code> | <code>[TagsRequest](amazon_inspector/models/tags_request.py) \| [TagsRequestDict](amazon_inspector/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_inspector/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_inspector/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_inspector/models/bad_request_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) for the resource to remove tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_inspector/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_inspector/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_inspector/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UsageApi

> Source: [UsageApi](amazon_inspector/apis/usage_api.py)

<details>
<summary><code>def list_usage_totals(*, body: UsageListRequest | UsageListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListUsageTotalsResponse, ListUsageTotalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Amazon Inspector usage totals over the last 30 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_api.with_raw_response.list_usage_totals()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListUsageTotalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsageTotalsErrorBody
```

**Async**

```python
result = await async_client.usage_api.with_raw_response.list_usage_totals()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListUsageTotalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsageTotalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UsageListRequest](amazon_inspector/models/usage_list_request.py) \| [UsageListRequestDict](amazon_inspector/models/usage_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[ListUsageTotalsResponse](amazon_inspector/models/list_usage_totals_response.py), [ListUsageTotalsErrorBody](amazon_inspector/errors/list_usage_totals_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListUsageTotalsResponse](amazon_inspector/models/list_usage_totals_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListUsageTotalsErrorBody](amazon_inspector/errors/list_usage_totals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Vulnerabilities

> Source: [Vulnerabilities](amazon_inspector/apis/vulnerabilities.py)

<details>
<summary><code>def search_vulnerabilities(*, body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchVulnerabilitiesResponse, SearchVulnerabilitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon Inspector coverage details for a specific vulnerability.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vulnerabilities.with_raw_response.search_vulnerabilities()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchVulnerabilitiesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchVulnerabilitiesErrorBody
```

**Async**

```python
result = await async_client.vulnerabilities.with_raw_response.search_vulnerabilities()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchVulnerabilitiesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchVulnerabilitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VulnerabilitiesSearchRequest](amazon_inspector/models/vulnerabilities_search_request.py) \| [VulnerabilitiesSearchRequestDict](amazon_inspector/models/vulnerabilities_search_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_inspector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_inspector/core/results.py)&#91;[SearchVulnerabilitiesResponse](amazon_inspector/models/search_vulnerabilities_response.py), [SearchVulnerabilitiesErrorBody](amazon_inspector/errors/search_vulnerabilities_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchVulnerabilitiesResponse](amazon_inspector/models/search_vulnerabilities_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchVulnerabilitiesErrorBody](amazon_inspector/errors/search_vulnerabilities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_inspector/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_inspector/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_inspector/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_inspector/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_inspector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

