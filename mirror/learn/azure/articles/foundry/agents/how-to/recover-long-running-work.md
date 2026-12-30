---
title: Recover long-running work after a crash - Microsoft Foundry | Microsoft Learn
description: Make a hosted agent's background responses crash-recoverable, and resume a recovered run from its last checkpoint instead of rerunning the whole turn.
canonicalUrl: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/recover-long-running-work
platformId: 5491d046-8292-aa6e-e07b-3e2b0fc3fbfd
---

# Recover long-running work after a crash - Microsoft Foundry

A [long-running hosted agent](../concepts/long-running-agent-resilience) can be interrupted at any time by a crash, an out-of-memory kill, a redeploy, or a scale-in. This article shows how to make your agent's background responses recoverable and how to resume a recovered run from its last checkpoint.

## Turn on crash recovery

Crash recovery is **off by default**. Enable it explicitly for the surface you use.

### Responses protocol

Set `resilient_background=True` on `ResponsesServerOptions`:

```python
from azure.ai.agentserver.responses import ResponsesAgentServerHost, ResponsesServerOptions

app = ResponsesAgentServerHost(
    options=ResponsesServerOptions(resilient_background=True),
)
```

Recovery applies only to responses that are **stored and run in the background** - that is, requests with `store=true` and `background=true`. When you enable the opt-in and the container crashes mid-response, the framework reinvokes your handler on restart, replays persisted stream events to reconnecting clients, and preserves conversation state.

Important

Without `resilient_background=True`, a background response that crashes is marked `failed` with `error.code="server_error"` - the framework does **not** reinvoke the handler. Foreground (`background=false`) responses are always marked `failed` on crash, because their client connection is already gone.

### Invocations / task primitives

When you build directly on the task primitives, you opt in to the resilient task subsystem. Call `set_resilient_tasks_enabled(True)` before host startup so the framework constructs the `TaskManager` and runs the startup recovery scan. Without it, `get_task_manager()` raises `TaskManagerNotInitialized` and `.run()` and `.start()` can't run a task. Declaring a `@task` doesn't enable the subsystem on its own:

```python
from azure.ai.agentserver.core.tasks import set_resilient_tasks_enabled

set_resilient_tasks_enabled(True)   # call at import time, before host lifespan startup
```

## What you get for free

When you turn on recovery, you get the framework half with no handler changes:

| Behavior | Detail |
| --- | --- |
| Handler reinvocation | The restarted container reenters your handler with the same request, input, and metadata. |
| Stream replay | Persisted SSE events replay to reconnecting clients. |
| Conversation lock | Prevents concurrent conflicting writes to the same conversation. |
| No-op cleanup | Marks nonrecoverable responses `failed` instead of silently rerunning them. |

A naive recovered handler still produces a correct response - it just reruns the whole turn. Making the recovered attempt *resume where it left off* is the handler half you take on when you need it.

## Detect a recovered entry

On reinvocation, branch on the recovery marker rather than reconstructing the original request.

# [Responses](#tab/responses)
```python
@app.response_handler
async def handler(request, context, cancellation_signal):
    if context.is_recovery and context.persisted_response is not None:
        # Seed from the last checkpoint instead of starting over.
        stream = ResponseEventStream(response_id=context.response_id, response=context.persisted_response)
        start_phase = len(stream.response.output)   # completed, checkpointed phases
    else:
        stream = ResponseEventStream(response_id=context.response_id, request=request)
        start_phase = 0
    ...
```

# [Tasks](#tab/tasks)
```python
from azure.ai.agentserver.core.storage import FoundryStateStore

@multi_turn_task(name="research")
async def research(ctx: TaskContext[dict]) -> dict:
    if ctx.entry_mode == "recovered":
        store = await FoundryStateStore.get_or_create(f"workflows/{ctx.task_id}")
        progress = await store.get_item("progress")
        last_done = progress.value.get("last_done_step", 0) if progress else 0   # resume from watermark
    else:
        last_done = 0
    ...
```

`ctx.entry_mode` is one of `"fresh"`, `"resumed"` (a later turn of a chain), or `"recovered"` (a previous lifetime didn't finish and the framework is reinvoking with the persisted input).

---

## Choose a resume strategy

Pick a strategy based on where your progress state lives.

| Strategy | Where progress lives | Recovery behavior |
| --- | --- | --- |
| Naive rerun | Nowhere | Rerun the whole turn. Correct, but unsafe for non-idempotent side effects unless they're fenced. |
| Framework checkpoints | Persisted response snapshots | Seed from `context.persisted_response`, resume after the checkpointed output items. |
| Upstream-owned resume | Your framework or app store | Rebuild from an agent-framework checkpoint or your database. See [Manage state for long-running agents](manage-task-state). |
| Watermark overlay | Small watermarks in a state store | Combine with any strategy to avoid repeating side effects the upstream can't deduplicate. |

Prefer phase boundaries that checkpoint cleanly: complete one output item per phase, then checkpoint. If a phase crashes before its checkpoint it reruns; after the checkpoint the recovered attempt skips it.

## Fence non-idempotent side effects

Before an action an upstream system can't deduplicate (for example, sending an email or charging a card), write a watermark to a durable store and keep it until the turn's result is durably recorded. Use `FoundryStateStore` from `azure-ai-agentserver-core`, and include `context.conversation_chain_id` in the store name so a recovered attempt uses the same store as the original attempt:

```python
from azure.ai.agentserver.core.storage import FoundryStateStore

store = await FoundryStateStore.get_or_create(f"fences/{context.conversation_chain_id}")
key = f"email-{context.response_id}"
if await store.get_item(key) is None:                 # not attempted yet in this turn
    await store.set_item(key, {"state": "pending"})   # fence before the side effect
    await email_service.send(...)
    await store.set_item(key, {"state": "sent"})
```

On a recovered entry, an existing watermark means the side effect was already attempted, so don't repeat it. If it's still `pending`, check with the upstream system before you retry. Clear the watermark only after the turn's result is durably recorded, for example after the checkpoint for that phase or when the response completes.

## Handle graceful shutdown

Graceful shutdown is different from terminal failure. A handler that can't finish during shutdown should defer for recovery so the record stays in progress and a later lifetime reclaims it:

```python
if context.shutdown.is_set():
    await context.exit_for_recovery()   # leaves the response in_progress for re-invocation
```

With the task primitives, check `ctx.shutdown.is_set()` and use `return await ctx.exit_for_recovery()`. The task version returns a marker that your handler must return.

Crash recovery reenters the same attempt state; it doesn't consume retry budget, and a wall-clock timeout doesn't reset because the process restarted.