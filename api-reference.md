# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonInspectorClient](amazon_inspector/client.py)

## Accountpermissions

> Source: [Accountpermissions](amazon_inspector/apis/accountpermissions.py)

<details>
<summary><code>def list_account_permissions(*, body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAccountPermissionsResponse</code></summary>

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
try:
    response = client.accountpermissions.list_account_permissions()
    # TODO: Handle 'response' of type ListAccountPermissionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountPermissionsErrorBody
```

**Async**

```python
try:
    response = await async_client.accountpermissions.list_account_permissions()
    # TODO: Handle 'response' of type ListAccountPermissionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountPermissionsErrorBody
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

**OnSuccess**: <code>[ListAccountPermissionsResponse](amazon_inspector/models/list_account_permissions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListAccountPermissionsErrorBody](amazon_inspector/errors/list_account_permissions_error.py)&#93;</code>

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
<summary><code>def delete_assessment_run(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_run_api.delete_assessment_run(XAmzTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentRunErrorBody
```

**Async**

```python
try:
    await async_client.assessment_run_api.delete_assessment_run(XAmzTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteAssessmentRunErrorBody](amazon_inspector/errors/delete_assessment_run_error.py)&#93;</code>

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
<summary><code>def describe_assessment_runs(x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_run_api.describe_assessment_runs(
        XAmzTargetDescribeAssessmentRuns.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_RUNS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAssessmentRunsErrorBody
```

**Async**

```python
try:
    await async_client.assessment_run_api.describe_assessment_runs(
        XAmzTargetDescribeAssessmentRuns.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_RUNS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAssessmentRunsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeAssessmentRunsErrorBody](amazon_inspector/errors/describe_assessment_runs_error.py)&#93;</code>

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
<summary><code>def list_assessment_runs(x_amz_target: XAmzTargetListAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_run_api.list_assessment_runs(XAmzTargetListAssessmentRuns.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUNS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentRunsErrorBody
```

**Async**

```python
try:
    await async_client.assessment_run_api.list_assessment_runs(
        XAmzTargetListAssessmentRuns.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUNS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentRunsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListAssessmentRunsErrorBody](amazon_inspector/errors/list_assessment_runs_error.py)&#93;</code>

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
<summary><code>def start_assessment_run(x_amz_target: XAmzTargetStartAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_run_api.start_assessment_run(XAmzTargetStartAssessmentRun.INSPECTOR_SERVICE_START_ASSESSMENT_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartAssessmentRunErrorBody
```

**Async**

```python
try:
    await async_client.assessment_run_api.start_assessment_run(
        XAmzTargetStartAssessmentRun.INSPECTOR_SERVICE_START_ASSESSMENT_RUN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartAssessmentRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[StartAssessmentRunErrorBody](amazon_inspector/errors/start_assessment_run_error.py)&#93;</code>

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
<summary><code>def stop_assessment_run(x_amz_target: XAmzTargetStopAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_run_api.stop_assessment_run(XAmzTargetStopAssessmentRun.INSPECTOR_SERVICE_STOP_ASSESSMENT_RUN)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopAssessmentRunErrorBody
```

**Async**

```python
try:
    await async_client.assessment_run_api.stop_assessment_run(
        XAmzTargetStopAssessmentRun.INSPECTOR_SERVICE_STOP_ASSESSMENT_RUN
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopAssessmentRunErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[StopAssessmentRunErrorBody](amazon_inspector/errors/stop_assessment_run_error.py)&#93;</code>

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
<summary><code>def create_assessment_target(x_amz_target: XAmzTargetInspector2AssessmentTargetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_target_api.create_assessment_target(
        XAmzTargetInspector2AssessmentTargetApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentTargetErrorBody
```

**Async**

```python
try:
    await async_client.assessment_target_api.create_assessment_target(
        XAmzTargetInspector2AssessmentTargetApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentTargetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateAssessmentTargetErrorBody](amazon_inspector/errors/create_assessment_target_error.py)&#93;</code>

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
<summary><code>def delete_assessment_target(x_amz_target: XAmzTargetDeleteAssessmentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_target_api.delete_assessment_target(
        XAmzTargetDeleteAssessmentTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentTargetErrorBody
```

**Async**

```python
try:
    await async_client.assessment_target_api.delete_assessment_target(
        XAmzTargetDeleteAssessmentTarget.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentTargetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteAssessmentTargetErrorBody](amazon_inspector/errors/delete_assessment_target_error.py)&#93;</code>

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
<summary><code>def describe_assessment_targets(x_amz_target: XAmzTargetDescribeAssessmentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_target_api.describe_assessment_targets(
        XAmzTargetDescribeAssessmentTargets.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAssessmentTargetsErrorBody
```

**Async**

```python
try:
    await async_client.assessment_target_api.describe_assessment_targets(
        XAmzTargetDescribeAssessmentTargets.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAssessmentTargetsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeAssessmentTargetsErrorBody](amazon_inspector/errors/describe_assessment_targets_error.py)&#93;</code>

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
<summary><code>def list_assessment_targets(x_amz_target: XAmzTargetListAssessmentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_target_api.list_assessment_targets(
        XAmzTargetListAssessmentTargets.INSPECTOR_SERVICE_LIST_ASSESSMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentTargetsErrorBody
```

**Async**

```python
try:
    await async_client.assessment_target_api.list_assessment_targets(
        XAmzTargetListAssessmentTargets.INSPECTOR_SERVICE_LIST_ASSESSMENT_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentTargetsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListAssessmentTargetsErrorBody](amazon_inspector/errors/list_assessment_targets_error.py)&#93;</code>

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
<summary><code>def update_assessment_target(x_amz_target: XAmzTargetUpdateAssessmentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_target_api.update_assessment_target(
        XAmzTargetUpdateAssessmentTarget.INSPECTOR_SERVICE_UPDATE_ASSESSMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentTargetErrorBody
```

**Async**

```python
try:
    await async_client.assessment_target_api.update_assessment_target(
        XAmzTargetUpdateAssessmentTarget.INSPECTOR_SERVICE_UPDATE_ASSESSMENT_TARGET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAssessmentTargetErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateAssessmentTargetErrorBody](amazon_inspector/errors/update_assessment_target_error.py)&#93;</code>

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
<summary><code>def create_assessment_template(x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_template_api.create_assessment_template(
        XAmzTargetInspector2AssessmentTemplateApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentTemplateErrorBody
```

**Async**

```python
try:
    await async_client.assessment_template_api.create_assessment_template(
        XAmzTargetInspector2AssessmentTemplateApi.INSPECTOR_SERVICE_CREATE_ASSESSMENT_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAssessmentTemplateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateAssessmentTemplateErrorBody](amazon_inspector/errors/create_assessment_template_error.py)&#93;</code>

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
<summary><code>def delete_assessment_template(x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_template_api.delete_assessment_template(
        XAmzTargetDeleteAssessmentTemplate.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentTemplateErrorBody
```

**Async**

```python
try:
    await async_client.assessment_template_api.delete_assessment_template(
        XAmzTargetDeleteAssessmentTemplate.INSPECTOR_SERVICE_DELETE_ASSESSMENT_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAssessmentTemplateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteAssessmentTemplateErrorBody](amazon_inspector/errors/delete_assessment_template_error.py)&#93;</code>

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
<summary><code>def describe_assessment_templates(x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_template_api.describe_assessment_templates(
        XAmzTargetDescribeAssessmentTemplates.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAssessmentTemplatesErrorBody
```

**Async**

```python
try:
    await async_client.assessment_template_api.describe_assessment_templates(
        XAmzTargetDescribeAssessmentTemplates.INSPECTOR_SERVICE_DESCRIBE_ASSESSMENT_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAssessmentTemplatesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeAssessmentTemplatesErrorBody](amazon_inspector/errors/describe_assessment_templates_error.py)&#93;</code>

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
<summary><code>def list_assessment_templates(x_amz_target: XAmzTargetListAssessmentTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.assessment_template_api.list_assessment_templates(
        XAmzTargetListAssessmentTemplates.INSPECTOR_SERVICE_LIST_ASSESSMENT_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentTemplatesErrorBody
```

**Async**

```python
try:
    await async_client.assessment_template_api.list_assessment_templates(
        XAmzTargetListAssessmentTemplates.INSPECTOR_SERVICE_LIST_ASSESSMENT_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentTemplatesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListAssessmentTemplatesErrorBody](amazon_inspector/errors/list_assessment_templates_error.py)&#93;</code>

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
<summary><code>def create_cis_scan_configuration(*, body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCisScanConfigurationResponse</code></summary>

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
try:
    response = client.cis.create_cis_scan_configuration(
        body=CisScanConfigurationCreateRequest(
            scan_name="sample",
            security_level=SecurityLevelVariantLenxao.LEVEL_1,
            schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:34", timezone="UTC"))),
            targets=CreateCisTargets(account_ids=["SELF"], target_resource_tags={"key": ["value"]}),
        ),
    )
    # TODO: Handle 'response' of type CreateCisScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCisScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.create_cis_scan_configuration(
        body=CisScanConfigurationCreateRequest(
            scan_name="sample",
            security_level=SecurityLevelVariantLenxao.LEVEL_1,
            schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:34", timezone="UTC"))),
            targets=CreateCisTargets(account_ids=["SELF"], target_resource_tags={"key": ["value"]}),
        ),
    )
    # TODO: Handle 'response' of type CreateCisScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCisScanConfigurationErrorBody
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

**OnSuccess**: <code>[CreateCisScanConfigurationResponse](amazon_inspector/models/create_cis_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateCisScanConfigurationErrorBody](amazon_inspector/errors/create_cis_scan_configuration_error.py)&#93;</code>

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
<summary><code>def delete_cis_scan_configuration(*, body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteCisScanConfigurationResponse</code></summary>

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
try:
    response = client.cis.delete_cis_scan_configuration(
        body=DeleteCisScanConfigurationResponse(
            scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
        ),
    )
    # TODO: Handle 'response' of type DeleteCisScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCisScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.delete_cis_scan_configuration(
        body=DeleteCisScanConfigurationResponse(
            scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
        ),
    )
    # TODO: Handle 'response' of type DeleteCisScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCisScanConfigurationErrorBody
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

**OnSuccess**: <code>[DeleteCisScanConfigurationResponse](amazon_inspector/models/delete_cis_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteCisScanConfigurationErrorBody](amazon_inspector/errors/delete_cis_scan_configuration_error.py)&#93;</code>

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
<summary><code>def get_cis_scan_report(*, body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCisScanReportResponse</code></summary>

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
try:
    response = client.cis.get_cis_scan_report(
        body=CisScanReportGetRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
            report_format=ReportFormat.PDF,
        ),
    )
    # TODO: Handle 'response' of type GetCisScanReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCisScanReportErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.get_cis_scan_report(
        body=CisScanReportGetRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
            report_format=ReportFormat.PDF,
        ),
    )
    # TODO: Handle 'response' of type GetCisScanReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCisScanReportErrorBody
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

**OnSuccess**: <code>[GetCisScanReportResponse](amazon_inspector/models/get_cis_scan_report_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetCisScanReportErrorBody](amazon_inspector/errors/get_cis_scan_report_error.py)&#93;</code>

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
<summary><code>def get_cis_scan_result_details(*, body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCisScanResultDetailsResponse</code></summary>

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
try:
    response = client.cis.get_cis_scan_result_details(
        body=CisScanResultDetailsGetRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
            target_resource_id="i-12341234",
            account_id="123412341234",
        ),
    )
    # TODO: Handle 'response' of type GetCisScanResultDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCisScanResultDetailsErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.get_cis_scan_result_details(
        body=CisScanResultDetailsGetRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
            target_resource_id="i-12341234",
            account_id="123412341234",
        ),
    )
    # TODO: Handle 'response' of type GetCisScanResultDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCisScanResultDetailsErrorBody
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

**OnSuccess**: <code>[GetCisScanResultDetailsResponse](amazon_inspector/models/get_cis_scan_result_details_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetCisScanResultDetailsErrorBody](amazon_inspector/errors/get_cis_scan_result_details_error.py)&#93;</code>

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
<summary><code>def list_cis_scan_configurations(*, body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCisScanConfigurationsResponse</code></summary>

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
try:
    response = client.cis.list_cis_scan_configurations(body=CisScanConfigurationListRequest())
    # TODO: Handle 'response' of type ListCisScanConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScanConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.list_cis_scan_configurations(body=CisScanConfigurationListRequest())
    # TODO: Handle 'response' of type ListCisScanConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScanConfigurationsErrorBody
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

**OnSuccess**: <code>[ListCisScanConfigurationsResponse](amazon_inspector/models/list_cis_scan_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCisScanConfigurationsErrorBody](amazon_inspector/errors/list_cis_scan_configurations_error.py)&#93;</code>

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
<summary><code>def list_cis_scan_results_aggregated_by_checks(*, body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCisScanResultsAggregatedByChecksResponse</code></summary>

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
try:
    response = client.cis.list_cis_scan_results_aggregated_by_checks(
        body=CisScanResultCheckListRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        ),
    )
    # TODO: Handle 'response' of type ListCisScanResultsAggregatedByChecksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScanResultsAggregatedByChecksErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.list_cis_scan_results_aggregated_by_checks(
        body=CisScanResultCheckListRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        ),
    )
    # TODO: Handle 'response' of type ListCisScanResultsAggregatedByChecksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScanResultsAggregatedByChecksErrorBody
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

**OnSuccess**: <code>[ListCisScanResultsAggregatedByChecksResponse](amazon_inspector/models/list_cis_scan_results_aggregated_by_checks_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCisScanResultsAggregatedByChecksErrorBody](amazon_inspector/errors/list_cis_scan_results_aggregated_by_checks_error.py)&#93;</code>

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
<summary><code>def list_cis_scan_results_aggregated_by_target_resource(*, body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCisScanResultsAggregatedByTargetResourceResponse</code></summary>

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
try:
    response = client.cis.list_cis_scan_results_aggregated_by_target_resource(
        body=CisScanResultResourceListRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        ),
    )
    # TODO: Handle 'response' of type ListCisScanResultsAggregatedByTargetResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScanResultsAggregatedByTargetResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.list_cis_scan_results_aggregated_by_target_resource(
        body=CisScanResultResourceListRequest(
            scan_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
        ),
    )
    # TODO: Handle 'response' of type ListCisScanResultsAggregatedByTargetResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScanResultsAggregatedByTargetResourceErrorBody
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

**OnSuccess**: <code>[ListCisScanResultsAggregatedByTargetResourceResponse](amazon_inspector/models/list_cis_scan_results_aggregated_by_target_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCisScanResultsAggregatedByTargetResourceErrorBody](amazon_inspector/errors/list_cis_scan_results_aggregated_by_target_resource_error.py)&#93;</code>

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
<summary><code>def list_cis_scans(*, body: CisScanListRequest | CisScanListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCisScansResponse</code></summary>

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
try:
    response = client.cis.list_cis_scans(body=CisScanListRequest())
    # TODO: Handle 'response' of type ListCisScansResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScansErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.list_cis_scans(body=CisScanListRequest())
    # TODO: Handle 'response' of type ListCisScansResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCisScansErrorBody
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

**OnSuccess**: <code>[ListCisScansResponse](amazon_inspector/models/list_cis_scans_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCisScansErrorBody](amazon_inspector/errors/list_cis_scans_error.py)&#93;</code>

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
<summary><code>def update_cis_scan_configuration(*, body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCisScanConfigurationResponse</code></summary>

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
try:
    response = client.cis.update_cis_scan_configuration(
        body=CisScanConfigurationUpdateRequest(
            scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
            scan_name="sample_new",
            security_level=SecurityLevelVariantLenxao.LEVEL_2,
            schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:56", timezone="UTC"))),
            targets=UpdateCisTargets(account_ids=["SELF"], target_resource_tags={"key2": ["value2"]}),
        ),
    )
    # TODO: Handle 'response' of type UpdateCisScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCisScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.cis.update_cis_scan_configuration(
        body=CisScanConfigurationUpdateRequest(
            scan_configuration_arn="arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
            scan_name="sample_new",
            security_level=SecurityLevelVariantLenxao.LEVEL_2,
            schedule=Schedule(daily=DailySchedule(start_time=Time(time_of_day="12:56", timezone="UTC"))),
            targets=UpdateCisTargets(account_ids=["SELF"], target_resource_tags={"key2": ["value2"]}),
        ),
    )
    # TODO: Handle 'response' of type UpdateCisScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCisScanConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateCisScanConfigurationResponse](amazon_inspector/models/update_cis_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateCisScanConfigurationErrorBody](amazon_inspector/errors/update_cis_scan_configuration_error.py)&#93;</code>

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
<summary><code>def send_cis_session_health(*, body: CissessionHealthSendRequest | CissessionHealthSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.cissession.send_cis_session_health(
        body=CissessionHealthSendRequest(
            scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38", session_token="624b746d-e080-44ae-8c1d-48e653365a31"
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendCisSessionHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.cissession.send_cis_session_health(
        body=CissessionHealthSendRequest(
            scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38", session_token="624b746d-e080-44ae-8c1d-48e653365a31"
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendCisSessionHealthErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[SendCisSessionHealthErrorBody](amazon_inspector/errors/send_cis_session_health_error.py)&#93;</code>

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
<summary><code>def send_cis_session_telemetry(*, body: CissessionTelemetrySendRequest | CissessionTelemetrySendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.cissession.send_cis_session_telemetry()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendCisSessionTelemetryErrorBody
```

**Async**

```python
try:
    response = await async_client.cissession.send_cis_session_telemetry()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendCisSessionTelemetryErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[SendCisSessionTelemetryErrorBody](amazon_inspector/errors/send_cis_session_telemetry_error.py)&#93;</code>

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
<summary><code>def start_cis_session(*, body: CissessionStartRequest | CissessionStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.cissession.start_cis_session(
        body=CissessionStartRequest(
            scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38",
            message=StartCisSessionMessage(session_token="624b746d-e080-44ae-8c1d-48e653365a31"),
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCisSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.cissession.start_cis_session(
        body=CissessionStartRequest(
            scan_job_id="624b746d-e080-44ae-8c1d-48e653365a38",
            message=StartCisSessionMessage(session_token="624b746d-e080-44ae-8c1d-48e653365a31"),
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCisSessionErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[StartCisSessionErrorBody](amazon_inspector/errors/start_cis_session_error.py)&#93;</code>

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
<summary><code>def stop_cis_session(*, body: CissessionStopRequest | CissessionStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.cissession.stop_cis_session(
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
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopCisSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.cissession.stop_cis_session(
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
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopCisSessionErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[StopCisSessionErrorBody](amazon_inspector/errors/stop_cis_session_error.py)&#93;</code>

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
<summary><code>def batch_associate_code_security_scan_configuration(*, body: CodesecurityScanConfigurationBatchAssociateRequest | CodesecurityScanConfigurationBatchAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchAssociateCodeSecurityScanConfigurationResponse</code></summary>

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
try:
    response = client.codesecurity.batch_associate_code_security_scan_configuration()
    # TODO: Handle 'response' of type BatchAssociateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAssociateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.batch_associate_code_security_scan_configuration()
    # TODO: Handle 'response' of type BatchAssociateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAssociateCodeSecurityScanConfigurationErrorBody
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

**OnSuccess**: <code>[BatchAssociateCodeSecurityScanConfigurationResponse](amazon_inspector/models/batch_associate_code_security_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchAssociateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/batch_associate_code_security_scan_configuration_error.py)&#93;</code>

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
<summary><code>def batch_disassociate_code_security_scan_configuration(*, body: CodesecurityScanConfigurationBatchDisassociateRequest | CodesecurityScanConfigurationBatchDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchDisassociateCodeSecurityScanConfigurationResponse</code></summary>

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
try:
    response = client.codesecurity.batch_disassociate_code_security_scan_configuration()
    # TODO: Handle 'response' of type BatchDisassociateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDisassociateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.batch_disassociate_code_security_scan_configuration()
    # TODO: Handle 'response' of type BatchDisassociateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDisassociateCodeSecurityScanConfigurationErrorBody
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

**OnSuccess**: <code>[BatchDisassociateCodeSecurityScanConfigurationResponse](amazon_inspector/models/batch_disassociate_code_security_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchDisassociateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/batch_disassociate_code_security_scan_configuration_error.py)&#93;</code>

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
<summary><code>def create_code_security_integration(*, body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCodeSecurityIntegrationResponse</code></summary>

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
try:
    response = client.codesecurity.create_code_security_integration()
    # TODO: Handle 'response' of type CreateCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCodeSecurityIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.create_code_security_integration()
    # TODO: Handle 'response' of type CreateCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCodeSecurityIntegrationErrorBody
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

**OnSuccess**: <code>[CreateCodeSecurityIntegrationResponse](amazon_inspector/models/create_code_security_integration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateCodeSecurityIntegrationErrorBody](amazon_inspector/errors/create_code_security_integration_error.py)&#93;</code>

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
<summary><code>def create_code_security_scan_configuration(*, body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateCodeSecurityScanConfigurationResponse</code></summary>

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
try:
    response = client.codesecurity.create_code_security_scan_configuration()
    # TODO: Handle 'response' of type CreateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.create_code_security_scan_configuration()
    # TODO: Handle 'response' of type CreateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCodeSecurityScanConfigurationErrorBody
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

**OnSuccess**: <code>[CreateCodeSecurityScanConfigurationResponse](amazon_inspector/models/create_code_security_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/create_code_security_scan_configuration_error.py)&#93;</code>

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
<summary><code>def delete_code_security_integration(*, body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteCodeSecurityIntegrationResponse</code></summary>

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
try:
    response = client.codesecurity.delete_code_security_integration()
    # TODO: Handle 'response' of type DeleteCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCodeSecurityIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.delete_code_security_integration()
    # TODO: Handle 'response' of type DeleteCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCodeSecurityIntegrationErrorBody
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

**OnSuccess**: <code>[DeleteCodeSecurityIntegrationResponse](amazon_inspector/models/delete_code_security_integration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteCodeSecurityIntegrationErrorBody](amazon_inspector/errors/delete_code_security_integration_error.py)&#93;</code>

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
<summary><code>def delete_code_security_scan_configuration(*, body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteCodeSecurityScanConfigurationResponse</code></summary>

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
try:
    response = client.codesecurity.delete_code_security_scan_configuration()
    # TODO: Handle 'response' of type DeleteCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.delete_code_security_scan_configuration()
    # TODO: Handle 'response' of type DeleteCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCodeSecurityScanConfigurationErrorBody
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

**OnSuccess**: <code>[DeleteCodeSecurityScanConfigurationResponse](amazon_inspector/models/delete_code_security_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/delete_code_security_scan_configuration_error.py)&#93;</code>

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
<summary><code>def get_code_security_integration(*, body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCodeSecurityIntegrationResponse</code></summary>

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
try:
    response = client.codesecurity.get_code_security_integration()
    # TODO: Handle 'response' of type GetCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCodeSecurityIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.get_code_security_integration()
    # TODO: Handle 'response' of type GetCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCodeSecurityIntegrationErrorBody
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

**OnSuccess**: <code>[GetCodeSecurityIntegrationResponse](amazon_inspector/models/get_code_security_integration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetCodeSecurityIntegrationErrorBody](amazon_inspector/errors/get_code_security_integration_error.py)&#93;</code>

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
<summary><code>def get_code_security_scan(*, body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCodeSecurityScanResponse</code></summary>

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
try:
    response = client.codesecurity.get_code_security_scan()
    # TODO: Handle 'response' of type GetCodeSecurityScanResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCodeSecurityScanErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.get_code_security_scan()
    # TODO: Handle 'response' of type GetCodeSecurityScanResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCodeSecurityScanErrorBody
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

**OnSuccess**: <code>[GetCodeSecurityScanResponse](amazon_inspector/models/get_code_security_scan_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetCodeSecurityScanErrorBody](amazon_inspector/errors/get_code_security_scan_error.py)&#93;</code>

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
<summary><code>def get_code_security_scan_configuration(*, body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCodeSecurityScanConfigurationResponse</code></summary>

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
try:
    response = client.codesecurity.get_code_security_scan_configuration()
    # TODO: Handle 'response' of type GetCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.get_code_security_scan_configuration()
    # TODO: Handle 'response' of type GetCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCodeSecurityScanConfigurationErrorBody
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

**OnSuccess**: <code>[GetCodeSecurityScanConfigurationResponse](amazon_inspector/models/get_code_security_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/get_code_security_scan_configuration_error.py)&#93;</code>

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
<summary><code>def list_code_security_integrations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCodeSecurityIntegrationsResponse</code></summary>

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
try:
    response = client.codesecurity.list_code_security_integrations()
    # TODO: Handle 'response' of type ListCodeSecurityIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCodeSecurityIntegrationsErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.list_code_security_integrations()
    # TODO: Handle 'response' of type ListCodeSecurityIntegrationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCodeSecurityIntegrationsErrorBody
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

**OnSuccess**: <code>[ListCodeSecurityIntegrationsResponse](amazon_inspector/models/list_code_security_integrations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCodeSecurityIntegrationsErrorBody](amazon_inspector/errors/list_code_security_integrations_error.py)&#93;</code>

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
<summary><code>def list_code_security_scan_configuration_associations(*, next_token: str | None = None, max_results: int | None = None, body: CodesecurityScanConfigurationAssociationsListRequest | CodesecurityScanConfigurationAssociationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCodeSecurityScanConfigurationAssociationsResponse</code></summary>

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
try:
    response = client.codesecurity.list_code_security_scan_configuration_associations()
    # TODO: Handle 'response' of type ListCodeSecurityScanConfigurationAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCodeSecurityScanConfigurationAssociationsErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.list_code_security_scan_configuration_associations()
    # TODO: Handle 'response' of type ListCodeSecurityScanConfigurationAssociationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCodeSecurityScanConfigurationAssociationsErrorBody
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

**OnSuccess**: <code>[ListCodeSecurityScanConfigurationAssociationsResponse](amazon_inspector/models/list_code_security_scan_configuration_associations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCodeSecurityScanConfigurationAssociationsErrorBody](amazon_inspector/errors/list_code_security_scan_configuration_associations_error.py)&#93;</code>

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
<summary><code>def list_code_security_scan_configurations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCodeSecurityScanConfigurationsResponse</code></summary>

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
try:
    response = client.codesecurity.list_code_security_scan_configurations()
    # TODO: Handle 'response' of type ListCodeSecurityScanConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCodeSecurityScanConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.list_code_security_scan_configurations()
    # TODO: Handle 'response' of type ListCodeSecurityScanConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCodeSecurityScanConfigurationsErrorBody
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

**OnSuccess**: <code>[ListCodeSecurityScanConfigurationsResponse](amazon_inspector/models/list_code_security_scan_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCodeSecurityScanConfigurationsErrorBody](amazon_inspector/errors/list_code_security_scan_configurations_error.py)&#93;</code>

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
<summary><code>def start_code_security_scan(*, body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartCodeSecurityScanResponse</code></summary>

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
try:
    response = client.codesecurity.start_code_security_scan()
    # TODO: Handle 'response' of type StartCodeSecurityScanResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCodeSecurityScanErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.start_code_security_scan()
    # TODO: Handle 'response' of type StartCodeSecurityScanResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCodeSecurityScanErrorBody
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

**OnSuccess**: <code>[StartCodeSecurityScanResponse](amazon_inspector/models/start_code_security_scan_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[StartCodeSecurityScanErrorBody](amazon_inspector/errors/start_code_security_scan_error.py)&#93;</code>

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
<summary><code>def update_code_security_integration(*, body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCodeSecurityIntegrationResponse</code></summary>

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
try:
    response = client.codesecurity.update_code_security_integration()
    # TODO: Handle 'response' of type UpdateCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCodeSecurityIntegrationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.update_code_security_integration()
    # TODO: Handle 'response' of type UpdateCodeSecurityIntegrationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCodeSecurityIntegrationErrorBody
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

**OnSuccess**: <code>[UpdateCodeSecurityIntegrationResponse](amazon_inspector/models/update_code_security_integration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateCodeSecurityIntegrationErrorBody](amazon_inspector/errors/update_code_security_integration_error.py)&#93;</code>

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
<summary><code>def update_code_security_scan_configuration(*, body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateCodeSecurityScanConfigurationResponse</code></summary>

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
try:
    response = client.codesecurity.update_code_security_scan_configuration()
    # TODO: Handle 'response' of type UpdateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCodeSecurityScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.codesecurity.update_code_security_scan_configuration()
    # TODO: Handle 'response' of type UpdateCodeSecurityScanConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCodeSecurityScanConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateCodeSecurityScanConfigurationResponse](amazon_inspector/models/update_code_security_scan_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateCodeSecurityScanConfigurationErrorBody](amazon_inspector/errors/update_code_security_scan_configuration_error.py)&#93;</code>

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
<summary><code>def batch_get_code_snippet(*, body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetCodeSnippetResponse</code></summary>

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
try:
    response = client.codesnippet.batch_get_code_snippet()
    # TODO: Handle 'response' of type BatchGetCodeSnippetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCodeSnippetErrorBody
```

**Async**

```python
try:
    response = await async_client.codesnippet.batch_get_code_snippet()
    # TODO: Handle 'response' of type BatchGetCodeSnippetResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCodeSnippetErrorBody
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

**OnSuccess**: <code>[BatchGetCodeSnippetResponse](amazon_inspector/models/batch_get_code_snippet_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchGetCodeSnippetErrorBody](amazon_inspector/errors/batch_get_code_snippet_error.py)&#93;</code>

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
<summary><code>def get_configuration(*, body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetConfigurationResponse</code></summary>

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
try:
    response = client.configuration.get_configuration()
    # TODO: Handle 'response' of type GetConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuration.get_configuration()
    # TODO: Handle 'response' of type GetConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetConfigurationErrorBody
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

**OnSuccess**: <code>[GetConfigurationResponse](amazon_inspector/models/get_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetConfigurationErrorBody](amazon_inspector/errors/get_configuration_error.py)&#93;</code>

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
<summary><code>def update_configuration(*, body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.configuration.update_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.configuration.update_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateConfigurationErrorBody](amazon_inspector/errors/update_configuration_error.py)&#93;</code>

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
<summary><code>def create_connector(*, body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateConnectorResponse</code></summary>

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
try:
    response = client.connector_api.create_connector(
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
    # TODO: Handle 'response' of type CreateConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.connector_api.create_connector(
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
    # TODO: Handle 'response' of type CreateConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateConnectorErrorBody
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

**OnSuccess**: <code>[CreateConnectorResponse](amazon_inspector/models/create_connector_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateConnectorErrorBody](amazon_inspector/errors/create_connector_error.py)&#93;</code>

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
<summary><code>def delete_connector(*, body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.connector_api.delete_connector(
        body=ConnectorDeleteRequest(
            connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.connector_api.delete_connector(
        body=ConnectorDeleteRequest(
            connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteConnectorErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteConnectorErrorBody](amazon_inspector/errors/delete_connector_error.py)&#93;</code>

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
<summary><code>def list_connectors(*, body: ConnectorListRequest | ConnectorListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConnectorsResponse</code></summary>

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
try:
    response = client.connector_api.list_connectors(
        body=ConnectorListRequest(
            max_results=10,
            filter_criteria=ConnectorFilterCriteria(
                connector_type=[ConnectorTypeFilter(value=ValueInspector2ConnectorApi.CUSTOMER_MANAGED)],
                provider=[ProviderFilter()],
            ),
        ),
    )
    # TODO: Handle 'response' of type ListConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorsErrorBody
```

**Async**

```python
try:
    response = await async_client.connector_api.list_connectors(
        body=ConnectorListRequest(
            max_results=10,
            filter_criteria=ConnectorFilterCriteria(
                connector_type=[ConnectorTypeFilter(value=ValueInspector2ConnectorApi.CUSTOMER_MANAGED)],
                provider=[ProviderFilter()],
            ),
        ),
    )
    # TODO: Handle 'response' of type ListConnectorsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorsErrorBody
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

**OnSuccess**: <code>[ListConnectorsResponse](amazon_inspector/models/list_connectors_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListConnectorsErrorBody](amazon_inspector/errors/list_connectors_error.py)&#93;</code>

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
<summary><code>def update_connector(*, body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateConnectorResponse</code></summary>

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
try:
    response = client.connector_api.update_connector(
        body=ConnectorUpdateRequest(
            connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a",
            provider_detail=ProviderDetailUpdate(azure=AzureProviderDetailUpdate(azure_regions=["eastus", "westus"])),
        ),
    )
    # TODO: Handle 'response' of type UpdateConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorErrorBody
```

**Async**

```python
try:
    response = await async_client.connector_api.update_connector(
        body=ConnectorUpdateRequest(
            connector_arn="arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a",
            provider_detail=ProviderDetailUpdate(azure=AzureProviderDetailUpdate(azure_regions=["eastus", "westus"])),
        ),
    )
    # TODO: Handle 'response' of type UpdateConnectorResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorErrorBody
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

**OnSuccess**: <code>[UpdateConnectorResponse](amazon_inspector/models/update_connector_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateConnectorErrorBody](amazon_inspector/errors/update_connector_error.py)&#93;</code>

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
<summary><code>def list_coverage(*, body: CoverageListRequest | CoverageListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCoverageResponse</code></summary>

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
try:
    response = client.coverage.list_coverage()
    # TODO: Handle 'response' of type ListCoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoverageErrorBody
```

**Async**

```python
try:
    response = await async_client.coverage.list_coverage()
    # TODO: Handle 'response' of type ListCoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoverageErrorBody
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

**OnSuccess**: <code>[ListCoverageResponse](amazon_inspector/models/list_coverage_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCoverageErrorBody](amazon_inspector/errors/list_coverage_error.py)&#93;</code>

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
<summary><code>def list_coverage_statistics(*, body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCoverageStatisticsResponse</code></summary>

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
try:
    response = client.coverage.list_coverage_statistics()
    # TODO: Handle 'response' of type ListCoverageStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoverageStatisticsErrorBody
```

**Async**

```python
try:
    response = await async_client.coverage.list_coverage_statistics()
    # TODO: Handle 'response' of type ListCoverageStatisticsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCoverageStatisticsErrorBody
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

**OnSuccess**: <code>[ListCoverageStatisticsResponse](amazon_inspector/models/list_coverage_statistics_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListCoverageStatisticsErrorBody](amazon_inspector/errors/list_coverage_statistics_error.py)&#93;</code>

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
<summary><code>def disable_delegated_admin_account(*, body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisableDelegatedAdminAccountResponse</code></summary>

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
try:
    response = client.delegatedadminaccounts.disable_delegated_admin_account()
    # TODO: Handle 'response' of type DisableDelegatedAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableDelegatedAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.delegatedadminaccounts.disable_delegated_admin_account()
    # TODO: Handle 'response' of type DisableDelegatedAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableDelegatedAdminAccountErrorBody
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

**OnSuccess**: <code>[DisableDelegatedAdminAccountResponse](amazon_inspector/models/disable_delegated_admin_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DisableDelegatedAdminAccountErrorBody](amazon_inspector/errors/disable_delegated_admin_account_error.py)&#93;</code>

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
<summary><code>def enable_delegated_admin_account(*, body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EnableDelegatedAdminAccountResponse</code></summary>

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
try:
    response = client.delegatedadminaccounts.enable_delegated_admin_account()
    # TODO: Handle 'response' of type EnableDelegatedAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableDelegatedAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.delegatedadminaccounts.enable_delegated_admin_account()
    # TODO: Handle 'response' of type EnableDelegatedAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableDelegatedAdminAccountErrorBody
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

**OnSuccess**: <code>[EnableDelegatedAdminAccountResponse](amazon_inspector/models/enable_delegated_admin_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[EnableDelegatedAdminAccountErrorBody](amazon_inspector/errors/enable_delegated_admin_account_error.py)&#93;</code>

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
<summary><code>def get_delegated_admin_account(*, request_options: RequestOptionsOrDict | None = None) -> GetDelegatedAdminAccountResponse</code></summary>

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
try:
    response = client.delegatedadminaccounts.get_delegated_admin_account()
    # TODO: Handle 'response' of type GetDelegatedAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDelegatedAdminAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.delegatedadminaccounts.get_delegated_admin_account()
    # TODO: Handle 'response' of type GetDelegatedAdminAccountResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDelegatedAdminAccountErrorBody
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

**OnSuccess**: <code>[GetDelegatedAdminAccountResponse](amazon_inspector/models/get_delegated_admin_account_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetDelegatedAdminAccountErrorBody](amazon_inspector/errors/get_delegated_admin_account_error.py)&#93;</code>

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
<summary><code>def list_delegated_admin_accounts(*, body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListDelegatedAdminAccountsResponse</code></summary>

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
try:
    response = client.delegatedadminaccounts.list_delegated_admin_accounts()
    # TODO: Handle 'response' of type ListDelegatedAdminAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDelegatedAdminAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.delegatedadminaccounts.list_delegated_admin_accounts()
    # TODO: Handle 'response' of type ListDelegatedAdminAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDelegatedAdminAccountsErrorBody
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

**OnSuccess**: <code>[ListDelegatedAdminAccountsResponse](amazon_inspector/models/list_delegated_admin_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListDelegatedAdminAccountsErrorBody](amazon_inspector/errors/list_delegated_admin_accounts_error.py)&#93;</code>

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
<summary><code>def disable(*, body: DisableRequest | DisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisableResponse</code></summary>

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
try:
    response = client.disable.disable()
    # TODO: Handle 'response' of type DisableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableErrorBody
```

**Async**

```python
try:
    response = await async_client.disable.disable()
    # TODO: Handle 'response' of type DisableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableErrorBody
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

**OnSuccess**: <code>[DisableResponse](amazon_inspector/models/disable_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DisableErrorBody](amazon_inspector/errors/disable_error.py)&#93;</code>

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
<summary><code>def get_ec2_deep_inspection_configuration(*, request_options: RequestOptionsOrDict | None = None) -> GetEc2DeepInspectionConfigurationResponse</code></summary>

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
try:
    response = client.ec2_deepinspectionconfiguration.get_ec2_deep_inspection_configuration()
    # TODO: Handle 'response' of type GetEc2DeepInspectionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEc2DeepInspectionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.ec2_deepinspectionconfiguration.get_ec2_deep_inspection_configuration()
    # TODO: Handle 'response' of type GetEc2DeepInspectionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEc2DeepInspectionConfigurationErrorBody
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

**OnSuccess**: <code>[GetEc2DeepInspectionConfigurationResponse](amazon_inspector/models/get_ec2_deep_inspection_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/get_ec2_deep_inspection_configuration_error.py)&#93;</code>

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
<summary><code>def update_ec2_deep_inspection_configuration(*, body: Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateEc2DeepInspectionConfigurationResponse</code></summary>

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
try:
    response = client.ec2_deepinspectionconfiguration.update_ec2_deep_inspection_configuration()
    # TODO: Handle 'response' of type UpdateEc2DeepInspectionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEc2DeepInspectionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.ec2_deepinspectionconfiguration.update_ec2_deep_inspection_configuration()
    # TODO: Handle 'response' of type UpdateEc2DeepInspectionConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEc2DeepInspectionConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateEc2DeepInspectionConfigurationResponse](amazon_inspector/models/update_ec2_deep_inspection_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/update_ec2_deep_inspection_configuration_error.py)&#93;</code>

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
<summary><code>def update_org_ec2_deep_inspection_configuration(*, body: Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.ec2_deepinspectionconfiguration.update_org_ec2_deep_inspection_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrgEc2DeepInspectionConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.ec2_deepinspectionconfiguration.update_org_ec2_deep_inspection_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrgEc2DeepInspectionConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateOrgEc2DeepInspectionConfigurationErrorBody](amazon_inspector/errors/update_org_ec2_deep_inspection_configuration_error.py)&#93;</code>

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
<summary><code>def batch_get_member_ec2_deep_inspection_status(*, body: Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetMemberEc2DeepInspectionStatusResponse</code></summary>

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
try:
    response = client.ec2_deepinspectionstatus.batch_get_member_ec2_deep_inspection_status()
    # TODO: Handle 'response' of type BatchGetMemberEc2DeepInspectionStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetMemberEc2DeepInspectionStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.ec2_deepinspectionstatus.batch_get_member_ec2_deep_inspection_status()
    # TODO: Handle 'response' of type BatchGetMemberEc2DeepInspectionStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetMemberEc2DeepInspectionStatusErrorBody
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

**OnSuccess**: <code>[BatchGetMemberEc2DeepInspectionStatusResponse](amazon_inspector/models/batch_get_member_ec2_deep_inspection_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchGetMemberEc2DeepInspectionStatusErrorBody](amazon_inspector/errors/batch_get_member_ec2_deep_inspection_status_error.py)&#93;</code>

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
<summary><code>def batch_update_member_ec2_deep_inspection_status(*, body: Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchUpdateMemberEc2DeepInspectionStatusResponse</code></summary>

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
try:
    response = client.ec2_deepinspectionstatus.batch_update_member_ec2_deep_inspection_status()
    # TODO: Handle 'response' of type BatchUpdateMemberEc2DeepInspectionStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateMemberEc2DeepInspectionStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.ec2_deepinspectionstatus.batch_update_member_ec2_deep_inspection_status()
    # TODO: Handle 'response' of type BatchUpdateMemberEc2DeepInspectionStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchUpdateMemberEc2DeepInspectionStatusErrorBody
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

**OnSuccess**: <code>[BatchUpdateMemberEc2DeepInspectionStatusResponse](amazon_inspector/models/batch_update_member_ec2_deep_inspection_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchUpdateMemberEc2DeepInspectionStatusErrorBody](amazon_inspector/errors/batch_update_member_ec2_deep_inspection_status_error.py)&#93;</code>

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
<summary><code>def enable(*, body: EnableRequest | EnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EnableResponse</code></summary>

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
try:
    response = client.enable.enable()
    # TODO: Handle 'response' of type EnableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableErrorBody
```

**Async**

```python
try:
    response = await async_client.enable.enable()
    # TODO: Handle 'response' of type EnableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableErrorBody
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

**OnSuccess**: <code>[EnableResponse](amazon_inspector/models/enable_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[EnableErrorBody](amazon_inspector/errors/enable_error.py)&#93;</code>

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
<summary><code>def get_encryption_key(scan_type: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None) -> GetEncryptionKeyResponse</code></summary>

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
try:
    response = client.encryptionkey.get_encryption_key("some example string", "some example string")
    # TODO: Handle 'response' of type GetEncryptionKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEncryptionKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.encryptionkey.get_encryption_key("some example string", "some example string")
    # TODO: Handle 'response' of type GetEncryptionKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEncryptionKeyErrorBody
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

**OnSuccess**: <code>[GetEncryptionKeyResponse](amazon_inspector/models/get_encryption_key_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetEncryptionKeyErrorBody](amazon_inspector/errors/get_encryption_key_error.py)&#93;</code>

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
<summary><code>def reset_encryption_key(*, body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.encryptionkey.reset_encryption_key()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetEncryptionKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.encryptionkey.reset_encryption_key()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResetEncryptionKeyErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ResetEncryptionKeyErrorBody](amazon_inspector/errors/reset_encryption_key_error.py)&#93;</code>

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
<summary><code>def update_encryption_key(*, body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.encryptionkey.update_encryption_key()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEncryptionKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.encryptionkey.update_encryption_key()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEncryptionKeyErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateEncryptionKeyErrorBody](amazon_inspector/errors/update_encryption_key_error.py)&#93;</code>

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
<summary><code>def create_filter(*, body: FiltersCreateRequest | FiltersCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFilterResponse</code></summary>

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
try:
    response = client.filters.create_filter()
    # TODO: Handle 'response' of type CreateFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.filters.create_filter()
    # TODO: Handle 'response' of type CreateFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFilterErrorBody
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

**OnSuccess**: <code>[CreateFilterResponse](amazon_inspector/models/create_filter_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateFilterErrorBody](amazon_inspector/errors/create_filter_error.py)&#93;</code>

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
<summary><code>def delete_filter(*, body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteFilterResponse</code></summary>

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
try:
    response = client.filters.delete_filter()
    # TODO: Handle 'response' of type DeleteFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.filters.delete_filter()
    # TODO: Handle 'response' of type DeleteFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFilterErrorBody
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

**OnSuccess**: <code>[DeleteFilterResponse](amazon_inspector/models/delete_filter_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DeleteFilterErrorBody](amazon_inspector/errors/delete_filter_error.py)&#93;</code>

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
<summary><code>def list_filters(*, body: FiltersListRequest | FiltersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFiltersResponse</code></summary>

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
try:
    response = client.filters.list_filters()
    # TODO: Handle 'response' of type ListFiltersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFiltersErrorBody
```

**Async**

```python
try:
    response = await async_client.filters.list_filters()
    # TODO: Handle 'response' of type ListFiltersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFiltersErrorBody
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

**OnSuccess**: <code>[ListFiltersResponse](amazon_inspector/models/list_filters_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListFiltersErrorBody](amazon_inspector/errors/list_filters_error.py)&#93;</code>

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
<summary><code>def update_filter(*, body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateFilterResponse</code></summary>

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
try:
    response = client.filters.update_filter()
    # TODO: Handle 'response' of type UpdateFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFilterErrorBody
```

**Async**

```python
try:
    response = await async_client.filters.update_filter()
    # TODO: Handle 'response' of type UpdateFilterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFilterErrorBody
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

**OnSuccess**: <code>[UpdateFilterResponse](amazon_inspector/models/update_filter_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateFilterErrorBody](amazon_inspector/errors/update_filter_error.py)&#93;</code>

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
<summary><code>def batch_get_finding_details(*, body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetFindingDetailsResponse</code></summary>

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
try:
    response = client.findings.batch_get_finding_details(
        body=FindingsDetailsBatchGetRequest(
            finding_arns=[
                "arn:aws:inspector2:eu-west-1:123456789012:finding/78b88cc9aa1d78b6e14fde90d774dde7",
                "arn:aws:inspector2:eu-west-1:111111111111:finding/78b88cc9aa1d78b6e14fde90d874dde7",
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetFindingDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetFindingDetailsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.batch_get_finding_details(
        body=FindingsDetailsBatchGetRequest(
            finding_arns=[
                "arn:aws:inspector2:eu-west-1:123456789012:finding/78b88cc9aa1d78b6e14fde90d774dde7",
                "arn:aws:inspector2:eu-west-1:111111111111:finding/78b88cc9aa1d78b6e14fde90d874dde7",
            ],
        ),
    )
    # TODO: Handle 'response' of type BatchGetFindingDetailsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetFindingDetailsErrorBody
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

**OnSuccess**: <code>[BatchGetFindingDetailsResponse](amazon_inspector/models/batch_get_finding_details_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchGetFindingDetailsErrorBody](amazon_inspector/errors/batch_get_finding_details_error.py)&#93;</code>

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
<summary><code>def describe_findings(x_amz_target: XAmzTargetInspector2FindingsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.findings.describe_findings(XAmzTargetInspector2FindingsApi.INSPECTOR_SERVICE_DESCRIBE_FINDINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeFindingsErrorBody
```

**Async**

```python
try:
    await async_client.findings.describe_findings(XAmzTargetInspector2FindingsApi.INSPECTOR_SERVICE_DESCRIBE_FINDINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeFindingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeFindingsErrorBody](amazon_inspector/errors/describe_findings_error.py)&#93;</code>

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
<summary><code>def get_findings_report_status(*, body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingsReportStatusResponse</code></summary>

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
try:
    response = client.findings.get_findings_report_status()
    # TODO: Handle 'response' of type GetFindingsReportStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsReportStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.get_findings_report_status()
    # TODO: Handle 'response' of type GetFindingsReportStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsReportStatusErrorBody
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

**OnSuccess**: <code>[GetFindingsReportStatusResponse](amazon_inspector/models/get_findings_report_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetFindingsReportStatusErrorBody](amazon_inspector/errors/get_findings_report_status_error.py)&#93;</code>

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
<summary><code>def list_finding_aggregations(*, body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFindingAggregationsResponse</code></summary>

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
try:
    response = client.findings.list_finding_aggregations()
    # TODO: Handle 'response' of type ListFindingAggregationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingAggregationsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.list_finding_aggregations()
    # TODO: Handle 'response' of type ListFindingAggregationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingAggregationsErrorBody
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

**OnSuccess**: <code>[ListFindingAggregationsResponse](amazon_inspector/models/list_finding_aggregations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListFindingAggregationsErrorBody](amazon_inspector/errors/list_finding_aggregations_error.py)&#93;</code>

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
<summary><code>def list_findings(*, body: FindingsListRequest | FindingsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFindingsResponse</code></summary>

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
try:
    response = client.findings.list_findings()
    # TODO: Handle 'response' of type ListFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.findings.list_findings()
    # TODO: Handle 'response' of type ListFindingsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsErrorBody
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

**OnSuccess**: <code>[ListFindingsResponse](amazon_inspector/models/list_findings_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListFindingsErrorBody](amazon_inspector/errors/list_findings_error.py)&#93;</code>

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
<summary><code>def list_findings_inspector2_findings_api(x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.findings.list_findings_inspector2_findings_api(XAmzTargetListFindings.INSPECTOR_SERVICE_LIST_FINDINGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsInspector2FindingsApiErrorBody
```

**Async**

```python
try:
    await async_client.findings.list_findings_inspector2_findings_api(
        XAmzTargetListFindings.INSPECTOR_SERVICE_LIST_FINDINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFindingsInspector2FindingsApiErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListFindingsInspector2FindingsApiErrorBody](amazon_inspector/errors/list_findings_inspector2_findings_api_error.py)&#93;</code>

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
<summary><code>def batch_get_free_trial_info(*, body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetFreeTrialInfoResponse</code></summary>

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
try:
    response = client.freetrialinfo_api.batch_get_free_trial_info()
    # TODO: Handle 'response' of type BatchGetFreeTrialInfoResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetFreeTrialInfoErrorBody
```

**Async**

```python
try:
    response = await async_client.freetrialinfo_api.batch_get_free_trial_info()
    # TODO: Handle 'response' of type BatchGetFreeTrialInfoResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetFreeTrialInfoErrorBody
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

**OnSuccess**: <code>[BatchGetFreeTrialInfoResponse](amazon_inspector/models/batch_get_free_trial_info_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchGetFreeTrialInfoErrorBody](amazon_inspector/errors/batch_get_free_trial_info_error.py)&#93;</code>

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
<summary><code>def associate_member(*, body: MembersAssociateRequest | MembersAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> AssociateMemberResponse</code></summary>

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
try:
    response = client.members.associate_member()
    # TODO: Handle 'response' of type AssociateMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.associate_member()
    # TODO: Handle 'response' of type AssociateMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateMemberErrorBody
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

**OnSuccess**: <code>[AssociateMemberResponse](amazon_inspector/models/associate_member_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[AssociateMemberErrorBody](amazon_inspector/errors/associate_member_error.py)&#93;</code>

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
<summary><code>def disassociate_member(*, body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisassociateMemberResponse</code></summary>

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
try:
    response = client.members.disassociate_member()
    # TODO: Handle 'response' of type DisassociateMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.disassociate_member()
    # TODO: Handle 'response' of type DisassociateMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateMemberErrorBody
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

**OnSuccess**: <code>[DisassociateMemberResponse](amazon_inspector/models/disassociate_member_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DisassociateMemberErrorBody](amazon_inspector/errors/disassociate_member_error.py)&#93;</code>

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
<summary><code>def get_member(*, body: MembersGetRequest | MembersGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetMemberResponse</code></summary>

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
try:
    response = client.members.get_member()
    # TODO: Handle 'response' of type GetMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.get_member()
    # TODO: Handle 'response' of type GetMemberResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMemberErrorBody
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

**OnSuccess**: <code>[GetMemberResponse](amazon_inspector/models/get_member_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetMemberErrorBody](amazon_inspector/errors/get_member_error.py)&#93;</code>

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
<summary><code>def list_members(*, body: MembersListRequest | MembersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListMembersResponse</code></summary>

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
try:
    response = client.members.list_members()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_members()
    # TODO: Handle 'response' of type ListMembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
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

**OnSuccess**: <code>[ListMembersResponse](amazon_inspector/models/list_members_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListMembersErrorBody](amazon_inspector/errors/list_members_error.py)&#93;</code>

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
<summary><code>def get_on_demand_scan_status(*, body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetOnDemandScanStatusResponse</code></summary>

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
try:
    response = client.ondemand.get_on_demand_scan_status()
    # TODO: Handle 'response' of type GetOnDemandScanStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOnDemandScanStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.ondemand.get_on_demand_scan_status()
    # TODO: Handle 'response' of type GetOnDemandScanStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOnDemandScanStatusErrorBody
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

**OnSuccess**: <code>[GetOnDemandScanStatusResponse](amazon_inspector/models/get_on_demand_scan_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetOnDemandScanStatusErrorBody](amazon_inspector/errors/get_on_demand_scan_status_error.py)&#93;</code>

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
<summary><code>def list_on_demand_scans(*, body: OndemandScansRequest | OndemandScansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListOnDemandScansResponse</code></summary>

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
try:
    response = client.ondemand.list_on_demand_scans()
    # TODO: Handle 'response' of type ListOnDemandScansResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOnDemandScansErrorBody
```

**Async**

```python
try:
    response = await async_client.ondemand.list_on_demand_scans()
    # TODO: Handle 'response' of type ListOnDemandScansResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListOnDemandScansErrorBody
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

**OnSuccess**: <code>[ListOnDemandScansResponse](amazon_inspector/models/list_on_demand_scans_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListOnDemandScansErrorBody](amazon_inspector/errors/list_on_demand_scans_error.py)&#93;</code>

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
<summary><code>def start_on_demand_scan(*, body: OndemandScanRequest | OndemandScanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartOnDemandScanResponse</code></summary>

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
try:
    response = client.ondemand.start_on_demand_scan()
    # TODO: Handle 'response' of type StartOnDemandScanResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartOnDemandScanErrorBody
```

**Async**

```python
try:
    response = await async_client.ondemand.start_on_demand_scan()
    # TODO: Handle 'response' of type StartOnDemandScanResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartOnDemandScanErrorBody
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

**OnSuccess**: <code>[StartOnDemandScanResponse](amazon_inspector/models/start_on_demand_scan_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[StartOnDemandScanErrorBody](amazon_inspector/errors/start_on_demand_scan_error.py)&#93;</code>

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
<summary><code>def add_attributes_to_findings(x_amz_target: XAmzTargetAddAttributesToFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.add_attributes_to_findings(
        XAmzTargetAddAttributesToFindings.INSPECTOR_SERVICE_ADD_ATTRIBUTES_TO_FINDINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddAttributesToFindingsErrorBody
```

**Async**

```python
try:
    await async_client.operations.add_attributes_to_findings(
        XAmzTargetAddAttributesToFindings.INSPECTOR_SERVICE_ADD_ATTRIBUTES_TO_FINDINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddAttributesToFindingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[AddAttributesToFindingsErrorBody](amazon_inspector/errors/add_attributes_to_findings_error.py)&#93;</code>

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
<summary><code>def create_exclusions_preview(x_amz_target: XAmzTargetCreateExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.create_exclusions_preview(
        XAmzTargetCreateExclusionsPreview.INSPECTOR_SERVICE_CREATE_EXCLUSIONS_PREVIEW
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateExclusionsPreviewErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_exclusions_preview(
        XAmzTargetCreateExclusionsPreview.INSPECTOR_SERVICE_CREATE_EXCLUSIONS_PREVIEW
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateExclusionsPreviewErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateExclusionsPreviewErrorBody](amazon_inspector/errors/create_exclusions_preview_error.py)&#93;</code>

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
<summary><code>def create_resource_group(x_amz_target: XAmzTargetCreateResourceGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.create_resource_group(XAmzTargetCreateResourceGroup.INSPECTOR_SERVICE_CREATE_RESOURCE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateResourceGroupErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_resource_group(
        XAmzTargetCreateResourceGroup.INSPECTOR_SERVICE_CREATE_RESOURCE_GROUP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateResourceGroupErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateResourceGroupErrorBody](amazon_inspector/errors/create_resource_group_error.py)&#93;</code>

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
<summary><code>def describe_cross_account_access_role(x_amz_target: XAmzTargetDescribeCrossAccountAccessRoleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_cross_account_access_role(
        XAmzTargetDescribeCrossAccountAccessRole.INSPECTOR_SERVICE_DESCRIBE_CROSS_ACCOUNT_ACCESS_ROLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeCrossAccountAccessRoleErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_cross_account_access_role(
        XAmzTargetDescribeCrossAccountAccessRole.INSPECTOR_SERVICE_DESCRIBE_CROSS_ACCOUNT_ACCESS_ROLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeCrossAccountAccessRoleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeCrossAccountAccessRoleErrorBody](amazon_inspector/errors/describe_cross_account_access_role_error.py)&#93;</code>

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
<summary><code>def describe_exclusions(x_amz_target: XAmzTargetDescribeExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_exclusions(XAmzTargetDescribeExclusions.INSPECTOR_SERVICE_DESCRIBE_EXCLUSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeExclusionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_exclusions(
        XAmzTargetDescribeExclusions.INSPECTOR_SERVICE_DESCRIBE_EXCLUSIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeExclusionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeExclusionsErrorBody](amazon_inspector/errors/describe_exclusions_error.py)&#93;</code>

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
<summary><code>def describe_resource_groups(x_amz_target: XAmzTargetDescribeResourceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_resource_groups(
        XAmzTargetDescribeResourceGroups.INSPECTOR_SERVICE_DESCRIBE_RESOURCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeResourceGroupsErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_resource_groups(
        XAmzTargetDescribeResourceGroups.INSPECTOR_SERVICE_DESCRIBE_RESOURCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeResourceGroupsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeResourceGroupsErrorBody](amazon_inspector/errors/describe_resource_groups_error.py)&#93;</code>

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
<summary><code>def describe_rules_packages(x_amz_target: XAmzTargetDescribeRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.describe_rules_packages(XAmzTargetDescribeRulesPackages.INSPECTOR_SERVICE_DESCRIBE_RULES_PACKAGES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRulesPackagesErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_rules_packages(
        XAmzTargetDescribeRulesPackages.INSPECTOR_SERVICE_DESCRIBE_RULES_PACKAGES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRulesPackagesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeRulesPackagesErrorBody](amazon_inspector/errors/describe_rules_packages_error.py)&#93;</code>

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
<summary><code>def get_assessment_report(x_amz_target: XAmzTargetGetAssessmentReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_assessment_report(XAmzTargetGetAssessmentReport.INSPECTOR_SERVICE_GET_ASSESSMENT_REPORT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentReportErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_assessment_report(
        XAmzTargetGetAssessmentReport.INSPECTOR_SERVICE_GET_ASSESSMENT_REPORT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAssessmentReportErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetAssessmentReportErrorBody](amazon_inspector/errors/get_assessment_report_error.py)&#93;</code>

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
<summary><code>def get_clusters_for_image(*, body: ClusterGetRequest | ClusterGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetClustersForImageResponse</code></summary>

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
try:
    response = client.operations.get_clusters_for_image()
    # TODO: Handle 'response' of type GetClustersForImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClustersForImageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_clusters_for_image()
    # TODO: Handle 'response' of type GetClustersForImageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClustersForImageErrorBody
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

**OnSuccess**: <code>[GetClustersForImageResponse](amazon_inspector/models/get_clusters_for_image_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetClustersForImageErrorBody](amazon_inspector/errors/get_clusters_for_image_error.py)&#93;</code>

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
<summary><code>def get_exclusions_preview(x_amz_target: XAmzTargetGetExclusionsPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_exclusions_preview(XAmzTargetGetExclusionsPreview.INSPECTOR_SERVICE_GET_EXCLUSIONS_PREVIEW)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExclusionsPreviewErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_exclusions_preview(
        XAmzTargetGetExclusionsPreview.INSPECTOR_SERVICE_GET_EXCLUSIONS_PREVIEW
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExclusionsPreviewErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetExclusionsPreviewErrorBody](amazon_inspector/errors/get_exclusions_preview_error.py)&#93;</code>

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
<summary><code>def get_telemetry_metadata(x_amz_target: XAmzTargetGetTelemetryMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.get_telemetry_metadata(XAmzTargetGetTelemetryMetadata.INSPECTOR_SERVICE_GET_TELEMETRY_METADATA)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTelemetryMetadataErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_telemetry_metadata(
        XAmzTargetGetTelemetryMetadata.INSPECTOR_SERVICE_GET_TELEMETRY_METADATA
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTelemetryMetadataErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetTelemetryMetadataErrorBody](amazon_inspector/errors/get_telemetry_metadata_error.py)&#93;</code>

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
<summary><code>def list_assessment_run_agents(x_amz_target: XAmzTargetListAssessmentRunAgentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_assessment_run_agents(
        XAmzTargetListAssessmentRunAgents.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUN_AGENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentRunAgentsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_assessment_run_agents(
        XAmzTargetListAssessmentRunAgents.INSPECTOR_SERVICE_LIST_ASSESSMENT_RUN_AGENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssessmentRunAgentsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListAssessmentRunAgentsErrorBody](amazon_inspector/errors/list_assessment_run_agents_error.py)&#93;</code>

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
<summary><code>def list_connector_scan_configurations(*, body: ConnectorscanconfigurationsListRequest | ConnectorscanconfigurationsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListConnectorScanConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_connector_scan_configurations(
        body=ConnectorscanconfigurationsListRequest(
            aws_config_connector_arns=[
                "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
            ],
            max_results=10,
        ),
    )
    # TODO: Handle 'response' of type ListConnectorScanConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorScanConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_connector_scan_configurations(
        body=ConnectorscanconfigurationsListRequest(
            aws_config_connector_arns=[
                "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
            ],
            max_results=10,
        ),
    )
    # TODO: Handle 'response' of type ListConnectorScanConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListConnectorScanConfigurationsErrorBody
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

**OnSuccess**: <code>[ListConnectorScanConfigurationsResponse](amazon_inspector/models/list_connector_scan_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListConnectorScanConfigurationsErrorBody](amazon_inspector/errors/list_connector_scan_configurations_error.py)&#93;</code>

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
<summary><code>def list_event_subscriptions(x_amz_target: XAmzTargetListEventSubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_event_subscriptions(
        XAmzTargetListEventSubscriptions.INSPECTOR_SERVICE_LIST_EVENT_SUBSCRIPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEventSubscriptionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_event_subscriptions(
        XAmzTargetListEventSubscriptions.INSPECTOR_SERVICE_LIST_EVENT_SUBSCRIPTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEventSubscriptionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListEventSubscriptionsErrorBody](amazon_inspector/errors/list_event_subscriptions_error.py)&#93;</code>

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
<summary><code>def list_exclusions(x_amz_target: XAmzTargetListExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_exclusions(XAmzTargetListExclusions.INSPECTOR_SERVICE_LIST_EXCLUSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExclusionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_exclusions(XAmzTargetListExclusions.INSPECTOR_SERVICE_LIST_EXCLUSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListExclusionsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListExclusionsErrorBody](amazon_inspector/errors/list_exclusions_error.py)&#93;</code>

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
<summary><code>def list_rules_packages(x_amz_target: XAmzTargetListRulesPackagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.list_rules_packages(XAmzTargetListRulesPackages.INSPECTOR_SERVICE_LIST_RULES_PACKAGES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRulesPackagesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_rules_packages(XAmzTargetListRulesPackages.INSPECTOR_SERVICE_LIST_RULES_PACKAGES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRulesPackagesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListRulesPackagesErrorBody](amazon_inspector/errors/list_rules_packages_error.py)&#93;</code>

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
<summary><code>def preview_agents(x_amz_target: XAmzTargetInspector2OperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.preview_agents(XAmzTargetInspector2OperationsApi.INSPECTOR_SERVICE_PREVIEW_AGENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PreviewAgentsErrorBody
```

**Async**

```python
try:
    await async_client.operations.preview_agents(XAmzTargetInspector2OperationsApi.INSPECTOR_SERVICE_PREVIEW_AGENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PreviewAgentsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[PreviewAgentsErrorBody](amazon_inspector/errors/preview_agents_error.py)&#93;</code>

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
<summary><code>def register_cross_account_access_role(x_amz_target: XAmzTargetRegisterCrossAccountAccessRoleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.register_cross_account_access_role(
        XAmzTargetRegisterCrossAccountAccessRole.INSPECTOR_SERVICE_REGISTER_CROSS_ACCOUNT_ACCESS_ROLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterCrossAccountAccessRoleErrorBody
```

**Async**

```python
try:
    await async_client.operations.register_cross_account_access_role(
        XAmzTargetRegisterCrossAccountAccessRole.INSPECTOR_SERVICE_REGISTER_CROSS_ACCOUNT_ACCESS_ROLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterCrossAccountAccessRoleErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[RegisterCrossAccountAccessRoleErrorBody](amazon_inspector/errors/register_cross_account_access_role_error.py)&#93;</code>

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
<summary><code>def remove_attributes_from_findings(x_amz_target: XAmzTargetRemoveAttributesFromFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.remove_attributes_from_findings(
        XAmzTargetRemoveAttributesFromFindings.INSPECTOR_SERVICE_REMOVE_ATTRIBUTES_FROM_FINDINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAttributesFromFindingsErrorBody
```

**Async**

```python
try:
    await async_client.operations.remove_attributes_from_findings(
        XAmzTargetRemoveAttributesFromFindings.INSPECTOR_SERVICE_REMOVE_ATTRIBUTES_FROM_FINDINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveAttributesFromFindingsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[RemoveAttributesFromFindingsErrorBody](amazon_inspector/errors/remove_attributes_from_findings_error.py)&#93;</code>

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
<summary><code>def scan_sbom(*, body: ScanSbomRequest | ScanSbomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ScanSbomResponse</code></summary>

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
try:
    response = client.operations.scan_sbom(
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
    # TODO: Handle 'response' of type ScanSbomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScanSbomErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.scan_sbom(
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
    # TODO: Handle 'response' of type ScanSbomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ScanSbomErrorBody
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

**OnSuccess**: <code>[ScanSbomResponse](amazon_inspector/models/scan_sbom_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ScanSbomErrorBody](amazon_inspector/errors/scan_sbom_error.py)&#93;</code>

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
<summary><code>def subscribe_to_event(x_amz_target: XAmzTargetSubscribeToEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.subscribe_to_event(XAmzTargetSubscribeToEvent.INSPECTOR_SERVICE_SUBSCRIBE_TO_EVENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SubscribeToEventErrorBody
```

**Async**

```python
try:
    await async_client.operations.subscribe_to_event(XAmzTargetSubscribeToEvent.INSPECTOR_SERVICE_SUBSCRIBE_TO_EVENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SubscribeToEventErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[SubscribeToEventErrorBody](amazon_inspector/errors/subscribe_to_event_error.py)&#93;</code>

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
<summary><code>def unsubscribe_from_event(x_amz_target: XAmzTargetUnsubscribeFromEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.operations.unsubscribe_from_event(XAmzTargetUnsubscribeFromEvent.INSPECTOR_SERVICE_UNSUBSCRIBE_FROM_EVENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnsubscribeFromEventErrorBody
```

**Async**

```python
try:
    await async_client.operations.unsubscribe_from_event(
        XAmzTargetUnsubscribeFromEvent.INSPECTOR_SERVICE_UNSUBSCRIBE_FROM_EVENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnsubscribeFromEventErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UnsubscribeFromEventErrorBody](amazon_inspector/errors/unsubscribe_from_event_error.py)&#93;</code>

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
<summary><code>def update_connector_scan_configuration(*, body: ConnectorscanconfigurationUpdateRequest | ConnectorscanconfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.update_connector_scan_configuration(
        body=ConnectorscanconfigurationUpdateRequest(
            aws_config_connector_arn="arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
            scan_configuration=ConnectorScanConfiguration(
                container_image_scanning=ConnectorContainerImageScanConfiguration(
                    push_duration="DAYS_30", pull_duration="DAYS_14"
                ),
            ),
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorScanConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_connector_scan_configuration(
        body=ConnectorscanconfigurationUpdateRequest(
            aws_config_connector_arn="arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
            scan_configuration=ConnectorScanConfiguration(
                container_image_scanning=ConnectorContainerImageScanConfiguration(
                    push_duration="DAYS_30", pull_duration="DAYS_14"
                ),
            ),
        ),
    )
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateConnectorScanConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateConnectorScanConfigurationErrorBody](amazon_inspector/errors/update_connector_scan_configuration_error.py)&#93;</code>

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
<summary><code>def describe_organization_configuration(*, request_options: RequestOptionsOrDict | None = None) -> DescribeOrganizationConfigurationResponse</code></summary>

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
try:
    response = client.organization_configuration.describe_organization_configuration()
    # TODO: Handle 'response' of type DescribeOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOrganizationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.organization_configuration.describe_organization_configuration()
    # TODO: Handle 'response' of type DescribeOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeOrganizationConfigurationErrorBody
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

**OnSuccess**: <code>[DescribeOrganizationConfigurationResponse](amazon_inspector/models/describe_organization_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[DescribeOrganizationConfigurationErrorBody](amazon_inspector/errors/describe_organization_configuration_error.py)&#93;</code>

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
<summary><code>def update_organization_configuration(*, body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateOrganizationConfigurationResponse</code></summary>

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
try:
    response = client.organization_configuration.update_organization_configuration()
    # TODO: Handle 'response' of type UpdateOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrganizationConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.organization_configuration.update_organization_configuration()
    # TODO: Handle 'response' of type UpdateOrganizationConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateOrganizationConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateOrganizationConfigurationResponse](amazon_inspector/models/update_organization_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UpdateOrganizationConfigurationErrorBody](amazon_inspector/errors/update_organization_configuration_error.py)&#93;</code>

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
<summary><code>def cancel_findings_report(*, body: ReportingCancelRequest | ReportingCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelFindingsReportResponse</code></summary>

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
try:
    response = client.reporting.cancel_findings_report()
    # TODO: Handle 'response' of type CancelFindingsReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelFindingsReportErrorBody
```

**Async**

```python
try:
    response = await async_client.reporting.cancel_findings_report()
    # TODO: Handle 'response' of type CancelFindingsReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelFindingsReportErrorBody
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

**OnSuccess**: <code>[CancelFindingsReportResponse](amazon_inspector/models/cancel_findings_report_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CancelFindingsReportErrorBody](amazon_inspector/errors/cancel_findings_report_error.py)&#93;</code>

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
<summary><code>def create_findings_report(*, body: ReportingCreateRequest | ReportingCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFindingsReportResponse</code></summary>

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
try:
    response = client.reporting.create_findings_report()
    # TODO: Handle 'response' of type CreateFindingsReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFindingsReportErrorBody
```

**Async**

```python
try:
    response = await async_client.reporting.create_findings_report()
    # TODO: Handle 'response' of type CreateFindingsReportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFindingsReportErrorBody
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

**OnSuccess**: <code>[CreateFindingsReportResponse](amazon_inspector/models/create_findings_report_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateFindingsReportErrorBody](amazon_inspector/errors/create_findings_report_error.py)&#93;</code>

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
<summary><code>def get_findings_report_status2(*, body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFindingsReportStatusResponse</code></summary>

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
try:
    response = client.reporting.get_findings_report_status2()
    # TODO: Handle 'response' of type GetFindingsReportStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsReportStatus2ErrorBody
```

**Async**

```python
try:
    response = await async_client.reporting.get_findings_report_status2()
    # TODO: Handle 'response' of type GetFindingsReportStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFindingsReportStatus2ErrorBody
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

**OnSuccess**: <code>[GetFindingsReportStatusResponse](amazon_inspector/models/get_findings_report_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetFindingsReportStatus2ErrorBody](amazon_inspector/errors/get_findings_report_status2_error.py)&#93;</code>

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
<summary><code>def cancel_sbom_export(*, body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CancelSbomExportResponse</code></summary>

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
try:
    response = client.sbomexport.cancel_sbom_export()
    # TODO: Handle 'response' of type CancelSbomExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelSbomExportErrorBody
```

**Async**

```python
try:
    response = await async_client.sbomexport.cancel_sbom_export()
    # TODO: Handle 'response' of type CancelSbomExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelSbomExportErrorBody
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

**OnSuccess**: <code>[CancelSbomExportResponse](amazon_inspector/models/cancel_sbom_export_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CancelSbomExportErrorBody](amazon_inspector/errors/cancel_sbom_export_error.py)&#93;</code>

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
<summary><code>def create_sbom_export(*, body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateSbomExportResponse</code></summary>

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
try:
    response = client.sbomexport.create_sbom_export()
    # TODO: Handle 'response' of type CreateSbomExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSbomExportErrorBody
```

**Async**

```python
try:
    response = await async_client.sbomexport.create_sbom_export()
    # TODO: Handle 'response' of type CreateSbomExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSbomExportErrorBody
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

**OnSuccess**: <code>[CreateSbomExportResponse](amazon_inspector/models/create_sbom_export_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[CreateSbomExportErrorBody](amazon_inspector/errors/create_sbom_export_error.py)&#93;</code>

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
<summary><code>def get_sbom_export(*, body: SbomexportGetRequest | SbomexportGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetSbomExportResponse</code></summary>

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
try:
    response = client.sbomexport.get_sbom_export()
    # TODO: Handle 'response' of type GetSbomExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSbomExportErrorBody
```

**Async**

```python
try:
    response = await async_client.sbomexport.get_sbom_export()
    # TODO: Handle 'response' of type GetSbomExportResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSbomExportErrorBody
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

**OnSuccess**: <code>[GetSbomExportResponse](amazon_inspector/models/get_sbom_export_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[GetSbomExportErrorBody](amazon_inspector/errors/get_sbom_export_error.py)&#93;</code>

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
<summary><code>def disable2(*, body: DisableRequest | DisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DisableResponse</code></summary>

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
try:
    response = client.scanning.disable2()
    # TODO: Handle 'response' of type DisableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Disable2ErrorBody
```

**Async**

```python
try:
    response = await async_client.scanning.disable2()
    # TODO: Handle 'response' of type DisableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Disable2ErrorBody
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

**OnSuccess**: <code>[DisableResponse](amazon_inspector/models/disable_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[Disable2ErrorBody](amazon_inspector/errors/disable2_error.py)&#93;</code>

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
<summary><code>def enable2(*, body: EnableRequest | EnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EnableResponse</code></summary>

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
try:
    response = client.scanning.enable2()
    # TODO: Handle 'response' of type EnableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Enable2ErrorBody
```

**Async**

```python
try:
    response = await async_client.scanning.enable2()
    # TODO: Handle 'response' of type EnableResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Enable2ErrorBody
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

**OnSuccess**: <code>[EnableResponse](amazon_inspector/models/enable_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[Enable2ErrorBody](amazon_inspector/errors/enable2_error.py)&#93;</code>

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
<summary><code>def batch_get_account_status(*, body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetAccountStatusResponse</code></summary>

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
try:
    response = client.status_api.batch_get_account_status()
    # TODO: Handle 'response' of type BatchGetAccountStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetAccountStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.status_api.batch_get_account_status()
    # TODO: Handle 'response' of type BatchGetAccountStatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetAccountStatusErrorBody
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

**OnSuccess**: <code>[BatchGetAccountStatusResponse](amazon_inspector/models/batch_get_account_status_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[BatchGetAccountStatusErrorBody](amazon_inspector/errors/batch_get_account_status_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_inspector/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_inspector/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource_inspector2_tags_api(x_amz_target: XAmzTargetInspector2TagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.list_tags_for_resource_inspector2_tags_api(
        XAmzTargetInspector2TagsApi.INSPECTOR_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceInspector2TagsApiErrorBody
```

**Async**

```python
try:
    await async_client.tags.list_tags_for_resource_inspector2_tags_api(
        XAmzTargetInspector2TagsApi.INSPECTOR_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceInspector2TagsApiErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListTagsForResourceInspector2TagsApiErrorBody](amazon_inspector/errors/list_tags_for_resource_inspector2_tags_api_error.py)&#93;</code>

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
<summary><code>def set_tags_for_resource(x_amz_target: XAmzTargetSetTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.set_tags_for_resource(XAmzTargetSetTagsForResource.INSPECTOR_SERVICE_SET_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.set_tags_for_resource(XAmzTargetSetTagsForResource.INSPECTOR_SERVICE_SET_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[SetTagsForResourceErrorBody](amazon_inspector/errors/set_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_inspector/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_inspector/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def list_usage_totals(*, body: UsageListRequest | UsageListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListUsageTotalsResponse</code></summary>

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
try:
    response = client.usage_api.list_usage_totals()
    # TODO: Handle 'response' of type ListUsageTotalsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUsageTotalsErrorBody
```

**Async**

```python
try:
    response = await async_client.usage_api.list_usage_totals()
    # TODO: Handle 'response' of type ListUsageTotalsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUsageTotalsErrorBody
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

**OnSuccess**: <code>[ListUsageTotalsResponse](amazon_inspector/models/list_usage_totals_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[ListUsageTotalsErrorBody](amazon_inspector/errors/list_usage_totals_error.py)&#93;</code>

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
<summary><code>def search_vulnerabilities(*, body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SearchVulnerabilitiesResponse</code></summary>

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
try:
    response = client.vulnerabilities.search_vulnerabilities()
    # TODO: Handle 'response' of type SearchVulnerabilitiesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchVulnerabilitiesErrorBody
```

**Async**

```python
try:
    response = await async_client.vulnerabilities.search_vulnerabilities()
    # TODO: Handle 'response' of type SearchVulnerabilitiesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchVulnerabilitiesErrorBody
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

**OnSuccess**: <code>[SearchVulnerabilitiesResponse](amazon_inspector/models/search_vulnerabilities_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_inspector/core/exceptions.py)&#91;[SearchVulnerabilitiesErrorBody](amazon_inspector/errors/search_vulnerabilities_error.py)&#93;</code>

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

