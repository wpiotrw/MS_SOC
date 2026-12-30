---
title: Long-running agent API reference - Microsoft Foundry | Microsoft Learn
description: 'API surface for building long-running, crash-resilient hosted agents with the AgentServer SDKs: task decorators, TaskContext, retry policy, resilient response options, and the streaming registry, in Python and C#.'
canonicalUrl: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/long-running-agent-reference
platformId: 9cbbc9e2-0124-a857-f7d9-79c45bc300aa
---

# Long-running agent API reference - Microsoft Foundry

This reference lists the AgentServer SDK surface for building [long-running, resilient hosted agents](long-running-agent-resilience): the resilient task primitives, the resilient Responses options, and the streaming registry. For the concepts behind these APIs, see [Resilience for long-running hosted agents](long-running-agent-resilience). For task-oriented walkthroughs, see the [how-to guides](../how-to/recover-long-running-work).

## Packages

The APIs on this page require at least the following package versions. The Python packages are generally available. The .NET packages are in preview, so install the latest prerelease version (for example, `dotnet add package Azure.AI.AgentServer.Core --prerelease`).

| Protocol | Python (minimum version) | .NET (preview) |
| --- | --- | --- |
| Core (tasks, streaming, storage) | `azure-ai-agentserver-core` ≥ 2.0.0 | `Azure.AI.AgentServer.Core`, latest prerelease |
| Responses | `azure-ai-agentserver-responses` ≥ 2.0.0 | `Azure.AI.AgentServer.Responses`, latest prerelease |
| Invocations | `azure-ai-agentserver-invocations` ≥ 1.0.0 | `Azure.AI.AgentServer.Invocations`, latest prerelease |

Note

Use the latest available version. The versions listed are the minimums that include the resilient task, resilient Responses, and streaming-registry APIs described here.

## Resilient tasks

The task primitives make a unit of work crash-resilient. The resilient task subsystem is **opt-in**: call `set_resilient_tasks_enabled(True)` before host startup so the framework constructs the `TaskManager` and runs the startup recovery scan (see Enable resilient tasks).

### Declare a task

# [Python](#tab/python)
```python
from datetime import timedelta
from azure.ai.agentserver.core.tasks import task, multi_turn_task, TaskContext, RetryPolicy

@task(name="summarize", timeout=timedelta(minutes=10), retry=RetryPolicy())
async def summarize(ctx: TaskContext[str]) -> str:
    ...

@multi_turn_task(name="chat", steerable=True)
async def chat(ctx: TaskContext[dict]) -> dict:
    ...
```

| Decorator | Purpose |
| --- | --- |
| `@task(*, name, title=None, timeout=None, retry=None)` | One-shot resilient work. One input produces one result. |
| `@multi_turn_task(*, name, title=None, timeout=None, retry=None, steerable=False)` | A conversation chain that stays `suspended` between turns. Set `steerable=True` to queue a new turn behind the active one. |

# [C#](#tab/csharp)
```csharp
using Azure.AI.AgentServer.Core.Tasks;

// Register the task engine, then declare tasks.
builder.Services.AddResilientTasks(credential);

TaskDefinition<string, string> summarize = builder.Services.AddResilientTask<string, string>("summarize", async (TaskContext<string> ctx, CancellationToken ct) =>
{
    // ...
    return result;
});

TaskDefinition<ChatInput, ChatOutput> chat = builder.Services.AddResilientMultiTurnTask<ChatInput, ChatOutput>("chat", async (ctx, ct) =>
{
    // ...
    return output;
}, steerable: true);
```

| Method | Purpose |
| --- | --- |
| `services.AddResilientTasks(TokenCredential)` | Registers the resilient task engine and recovery scanner. |
| `services.AddResilientTask<TInput,TOutput>(name, handler, configure?)` | Declares one-shot resilient work. Returns the `TaskDefinition<TInput,TOutput>` you call `RunAsync` / `StartAsync` on. |
| `services.AddResilientMultiTurnTask<TInput,TOutput>(name, handler, steerable, configure?)` | Declares a multi-turn chain. Returns a `TaskDefinition<TInput,TOutput>`. |

---

### Run a task

# [Python](#tab/python)
```python
# One-shot: run returns the output directly.
result = await summarize.run(input="...")

# Multi-turn: same task_id resumes the chain; if_last_input_id enforces ordering.
r = await chat.run(task_id="conv-7", input={"msg": "hi"}, input_id="turn-2", if_last_input_id=prev_id)

# Fire-and-track: start returns a TaskRun handle.
run = await chat.start(task_id="conv-7", input={"msg": "hi"})
```

| Call | Returns | Notes |
| --- | --- | --- |
| `await task.run(*, input, task_id=None, input_id=None, if_last_input_id=None)` | `Output` | Runs to completion and returns the result. `if_last_input_id` requires `input_id`. |
| `task.start(*, input, task_id=None, input_id=None, if_last_input_id=None)` | `TaskRun[Output]` | Returns a handle you can await or cancel. |

# [C#](#tab/csharp)
```csharp
// Resolve the task and run it.
var run = await task.StartAsync(input, new RunOptions
{
    TaskId = "conv-7",
    InputId = "turn-2",
    IfLastInputId = prevId,
});
var output = await run.Completion;
```

`RunOptions` carries `TaskId`, `InputId`, and `IfLastInputId` (the ordering precondition, which requires an explicit `InputId`).

---

### `TaskContext`

The handler receives a `TaskContext` describing the current attempt.

| Python (`TaskContext[Input]`) | C# (`TaskContext<T>`) | Description |
| --- | --- | --- |
| `input` | `Input` | The value the caller passed. Persisted before the handler runs. |
| `task_id` | `TaskId` | The durable work identity. |
| `input_id` | `InputId` | The per-turn/per-input identity. |
| `entry_mode` | `EntryMode` | `fresh`, `resumed`, or `recovered`. |
| `retry_attempt` | `RetryAttempt` | 0 on the first try. |
| `recovery_count` | `RecoveryCount` | Number of crash recoveries for this attempt. |
| `is_steered_turn` | `IsSteeredTurn` | `True` if this turn was promoted from the steering queue. |
| `pending_input_count` | `PendingInputCount` | How many newer turns are queued. |
| `cancel` | `Cancellation` | Cooperative cancel signal (any cause). |
| `cancel_requested` | `CancelRequested` | Cause: an explicit cancel was requested. |
| `timeout_exceeded` | `TimeoutExceeded` | Cause: the per-task timeout fired. |
| `shutdown` | `Shutdown` | The container is shutting down. |
| `await ctx.exit_for_recovery()` | `await ctx.ExitForRecoveryAsync()` | Defer unfinished work; leaves the record in progress for a later lifetime. |

`entry_mode` / `EntryMode` values:

| Value | Meaning |
| --- | --- |
| `fresh` / `Fresh` | First execution for this `(task_id, input_id)`. |
| `resumed` / `Resumed` | A subsequent turn of an existing chain. |
| `recovered` / `Recovered` | A previous lifetime ran this attempt and didn't finish; re-invoked with the persisted input. |

### `TaskRun`

The handle returned by `start` / `StartAsync`.

| Python (`TaskRun[Output]`) | C# (`TaskRun<T>`) | Description |
| --- | --- | --- |
| `task_id` | `TaskId` | The work identity. |
| `input_id` | `InputId` | The input identity. |
| `is_queued` | `IsQueued` | `True` if this input was queued behind an active steerable turn. |
| `await run.result()` | `await run.Completion` | Await the output. |
| `await run.cancel()` | `await run.RequestCancellationAsync()` | Cooperatively cancel. |
| `await run` | — | Awaitable directly. |

### Retry policy

Retries apply to handler failures, not to crash recovery. Crash recovery re-enters the same attempt and doesn't consume retry budget.

# [Python](#tab/python)
```python
from azure.ai.agentserver.core.tasks import RetryPolicy

RetryPolicy(
    initial_delay=timedelta(seconds=1),   # base delay
    backoff_coefficient=2.0,              # multiplier per attempt (>= 1.0)
    max_delay=timedelta(seconds=60),      # cap
    max_attempts=3,                       # total tries, including the first
)
RetryPolicy.no_retry()                    # single attempt
```

Delay formula: `min(initial_delay * backoff_coefficient ** attempt, max_delay)`.

# [C#](#tab/csharp)
```csharp
using Azure.Core;

var retry = new TaskRetryPolicy
{
    MaxAttempts = 3,
    Delay = DelayStrategy.CreateExponentialDelayStrategy(
        initialDelay: TimeSpan.FromSeconds(1), maxDelay: TimeSpan.FromSeconds(60)),
};
```

Properties: `Delay` (an `Azure.Core.DelayStrategy`), `MaxAttempts`, `RetryOn`.

---

### Task status and exceptions

`TaskRunStatus` (C#) / status values: `Pending`, `InProgress`, `Suspended`, `Completed`.

| Python exception | C# exception | Raised when |
| --- | --- | --- |
| `TaskConflictError` | — | A concurrent non-steerable `start` hit an in-flight task. |
| `TaskCancelled` | — | The run was cancelled. |
| `TaskFailed` | — | The handler failed terminally. |
| `TaskDeferred` | — | Work was deferred for recovery. |
| `SteeringQueueFull` | — | The steering queue is at capacity. |
| `LastInputIdPreconditionFailed` | — | `if_last_input_id` / `IfLastInputId` didn't match. |
| `InputTooLarge` | — | The input exceeded the task payload limit (~10 MiB). |

In C#, task-framework failures surface as a single `ResilientTaskException`. Read its `ErrorCode` (`Conflict`, `PreconditionFailed`, `QueueFull`, `HandlerError`, `ExhaustedRetries`, or `NotEnabled`). Cancellation surfaces as `OperationCanceledException`, and argument validation, such as an oversized input, as `ArgumentException`. A run that's deferred for recovery doesn't throw; its `Completion` task stays pending.

### Enable resilient tasks

The resilient task subsystem is **opt-in**. Call `set_resilient_tasks_enabled(True)` before host startup (typically at import time) so `AgentServerHost` constructs the `TaskManager` and runs the startup recovery scan. Without it, `get_task_manager()` raises `TaskManagerNotInitialized` and `.run()` / `.start()` can't run a task—declaring a `@task` or `@multi_turn_task` doesn't enable the subsystem on its own.

# [Python](#tab/python)
```python
from azure.ai.agentserver.core.tasks import set_resilient_tasks_enabled
set_resilient_tasks_enabled(True)   # call at import time, before host startup
```

# [C#](#tab/csharp)
```csharp
builder.Services.AddResilientTasks(credential);
builder.Services.SetResilientTasksEnabled();   // opt in before host startup
```

Resilient tasks are opt-in in C# too. Without `SetResilientTasksEnabled()`, running a task throws `ResilientTaskException` with the `NotEnabled` error code.

---

### Task ownership

In a hosted agent, each task belongs to the agent and session that created it. The SDK records the agent name from the platform-provided `FOUNDRY_AGENT_NAME` environment variable and the ID of the current session on every task. The service compares those values with the agent and session in the hosted agent's credential. If they don't match, the Tasks API rejects the request with HTTP 403 and the error code `hosted_agent_task_scope_mismatch`.

Keep the agent name and session consistent:

- Make sure the process that runs your agent server inherits `FOUNDRY_AGENT_NAME` and `FOUNDRY_AGENT_SESSION_ID` unchanged. Don't start the server with a fresh environment, and don't clear or overwrite these variables in code. A local `.env` file that sets them to blank or placeholder values and is loaded with override enabled, such as `load_dotenv(override=True)`, also replaces the platform values.
- If `FOUNDRY_AGENT_NAME` is empty when the agent server starts, the SDK uses a placeholder agent name: `default` in Python and `unknown-agent` in C#. In a hosted agent, task creation, task listing, and lease renewal then fail because the placeholder doesn't match your agent's name.
- Create, read, and update only the tasks of the agent and session that the request runs in. A hosted agent can't use the Tasks API to act on another agent's or session's tasks.

To confirm the values your agent server sees, log `FOUNDRY_AGENT_NAME` and `FOUNDRY_AGENT_SESSION_ID` at startup in a hosted session. For the full list of platform variables, see [Configure environment variables for a hosted agent](../how-to/configure-hosted-agent-env-variables#review-platform-environment-variables).

## Resilient Responses options

Set on `ResponsesServerOptions` when constructing the host. Both flags default to off.

# [Python](#tab/python)
```python
from azure.ai.agentserver.responses import ResponsesAgentServerHost, ResponsesServerOptions

app = ResponsesAgentServerHost(
    options=ResponsesServerOptions(
        resilient_background=True,       # re-invoke stored background responses after a crash
        steerable_conversations=True,    # queue a new turn instead of 409 conversation_locked
        default_fetch_history_count=100,
        sse_keep_alive_interval_seconds=None,
        shutdown_grace_period_seconds=10,
    ),
)
```

# [C#](#tab/csharp)
```csharp
var options = new ResponsesServerOptions
{
    ResilientBackground = true,
    SteerableConversations = true,
    DefaultFetchHistoryCount = 100,
};
```

---

| Python | C# | Default | Description |
| --- | --- | --- | --- |
| `resilient_background` | `ResilientBackground` | `False` | Re-invoke the handler on restart. Applies only to `store=true`, `background=true` responses. |
| `steerable_conversations` | `SteerableConversations` | `False` | Queue a concurrent turn instead of rejecting it. |
| `default_fetch_history_count` | `DefaultFetchHistoryCount` | `-1` (unlimited) | Max history items hydrated per turn. Set a positive value to cap it. In versions 2.0.0 and 2.1.0 of `azure-ai-agentserver-responses`, the default is `100` and `-1` isn't accepted. |
| `sse_keep_alive_interval_seconds` | — | `None` | SSE keep-alive interval. |
| `shutdown_grace_period_seconds` | — | `10` | Seconds to wait for in-flight work on shutdown. |

### Recovery-aware `ResponseContext`

Available on the response handler's `context` when resilience is enabled.

| Python | C# | Description |
| --- | --- | --- |
| `context.is_recovery` | `IsRecovery` | `True` when the handler was re-invoked after a crash. |
| `context.persisted_response` | `PersistedResponse` | The last durably checkpointed response snapshot. |
| `context.conversation_chain_metadata` | `ConversationChainMetadata` | Small cross-turn references and watermarks. |
| — | `ConversationChainId` | Stable identity of the conversation chain. |
| `context.is_steered_turn` | `IsSteeredTurn` | `True` if this turn was promoted from the steering queue. |
| `context.pending_input_count` | `PendingInputCount` | Newer turns waiting in the queue. |
| `await context.exit_for_recovery()` | `await ExitForRecoveryAsync()` | Defer for recovery on shutdown; leaves the response `in_progress`. |

## Streaming registry

Pick one backing at startup, then look streams up by a per-turn id.

# [Python](#tab/python)
```python
from azure.ai.agentserver.core.streaming import streams

streams.use_in_memory_live()                                        # no replay, no restart survival
streams.use_in_memory_replay(cursor_fn=lambda e: e["n"], ttl_seconds=600)
streams.use_file_backed_replay(cursor_fn=lambda e: e["n"])

stream = await streams.get_or_create(invocation_id)
await stream.emit({"n": 0, "delta": "..."})
async for event in stream.subscribe(after=last_cursor):
    ...
await stream.close()
```

| Configurator | Replay | Survives restart |
| --- | --- | --- |
| `use_in_memory_live()` | No | No |
| `use_in_memory_replay(*, cursor_fn=None, ttl_seconds=None)` | Yes, within TTL | No |
| `use_file_backed_replay(*, storage_dir=None, cursor_fn=None, ttl_seconds=None, serializer=None, deserializer=None)` | Yes, within TTL | Yes |

Registry operations: `await streams.get_or_create(id)`, `await streams.delete(id)`. Pass `cursor_fn` to enable `subscribe(after=...)` and `last_cursor()`.

# [C#](#tab/csharp)
```csharp
using Azure.AI.AgentServer.Core.Streaming;

builder.Services.AddAgentEventStreams(options =>
{
    // Configure the backing (live / replay / file-backed) via AgentEventStreamOptions.
});

// Resolve the registry and obtain a per-turn stream.
AgentEventStream stream = await registry.GetOrCreateAsync(invocationId);
```

Backings (set on `AgentEventStreamOptions`): `UseInMemoryLive()` (live), `UseInMemoryReplay()` (in-memory replay), `UseFileBackedReplay()` (persistent). Registry: `AgentEventStreamRegistry`.

---

Streaming exceptions: `EventStreamClosedError`/`AgentEventStreamClosedException`, `EventStreamNotFoundError`/`AgentEventStreamNotFoundException`, and the base `EventStreamError`/`AgentEventStreamException`.