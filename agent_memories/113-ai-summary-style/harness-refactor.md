# AI Summary Provider, Guardrail and Consumer Boundaries

## Current ownership

The 2026-12-27 refactor preserves the source-preserving summary behavior from
[evaluation](evaluation.md#randomized-factuality-follow-up). It does not retune
source extraction, improve the remaining unsupported ending or rerun live model grading.

```text
SummaryGenerationService (source resolution, cache and archive status)
  -> AiSummaryService (logical run, bounded reselect, summary metrics)
       -> prepareAiSummary (blocking input decision + per-run source context)
       -> OllamaClientService.generate (raw provider response)
       -> validateAiSummaryOutput (local output decision)

HealthCheckService
  -> AiSummaryService.getMetrics (compatible combined public shape)
       -> OllamaClientService.getMetrics (provider configuration and health)
```

| Owner | Responsibilities | Explicit exclusions |
| --- | --- | --- |
| `backend/src/modules/ollama/ollama-client.service.ts` | Model configuration, one `/api/generate` request, health probe/cache/coalescing, HTTP deadlines | Legislative prompts, source candidates, output acceptance, domain retries and summary counters |
| `backend/src/modules/ai-summary/ai-summary-source.util.ts` | Existing pure source extraction and filler filtering | Network, persistence and execution state |
| `backend/src/modules/ai-summary/ai-summary.guardrail.ts` | Blocking input preparation, constrained schema, typed output decisions, retry prompt | Provider imports, Nest DI, network and database work |
| `backend/src/modules/ai-summary/ai-summary.service.ts` | Guarded sequence, at most two calls, summary counters and combined metrics | HTTP implementation, source mutation, archive/cache writes |
| `backend/src/modules/crawling/summary-generation.service.ts` | Existing live/archive/diffchain source precedence, cache handling and READY/UNAVAILABLE decisions | Raw provider access and policy implementation |

The prompt utility lives with the AI summary policy. Input preparation computes
candidates once; the prompt and schema use that same set. There are no forwarding
modules under Ollama and no universal middleware registry or single-implementation
strategy framework. `AiSummaryModule` imports the provider module and exports only
`AiSummaryService`; crawling and health modules depend on it. The root's redundant
provider-module import was removed.

## Harness ideas and bounded adaptation

The implementation borrows lifecycle boundaries, not an SDK dependency:

- [OpenAI Agents SDK guardrails source](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/guardrails.md): blocking input checks run before model work; output checks run before acceptance; guardrail verdicts are distinct from client exceptions. LawCast uses typed decisions instead of exceptions for ordinary rejection.
- [Cloudflare Think harness](https://developers.cloudflare.com/agents/harnesses/think/index.md): the harness owns the execution lifecycle around a supplied model, while application jobs own external acceptance/recovery and side effects. LawCast separates its small execution service from the transport and archive consumer rather than importing the chat/session/tool runtime.

Retrieved Markdown snapshots are in `_workspace/summary-harness/references/`.
No package, model, configuration variable, session system, dynamic rule registration,
durable workflow or new retry framework was added. The existing two-call ceiling
is fixed application behavior, not a configurable extension point.

## Guardrail contract

- Input: `ready` with prepared source/prompt/schema, or `blocked/no_candidates`.
- Output: `accepted` with source-owned summary/sourceId, or `rejected` with
  `invalid_json`, `invalid_selection` or `unknown_candidate`.
- Provider schema is advisory at the trust boundary: local parsing still rejects
  extra fields, non-integer IDs, absent IDs, invented text and non-string output.
- Each run binds its own whitelist; acceptance never depends on a prior run.
- Input blocks before inference. Only output rejection permits one reselect.
  A provider exception stops immediately and is counted as a logical failure.
- Diagnostics log attempt/reason metadata, not raw model text, source or prompt.
- Raw `generate()` does not turn provider failures into nullable policy outcomes;
  it propagates exceptions. It forces the configured model and non-streaming mode.
- The evaluation CLI observes public `generate()` calls. It no longer accesses
  the client's private Axios instance or fabricates a prompt for skipped inference.

## Compatibility and metric semantics

The public `ollama` envelope still contains configuration, model, health and summary
fields. `HealthCheckService` retains its existing aggregate cache and forced-check
behavior. Domain counters count logical runs, not the number of model attempts.
Disabled/misconfigured input and missing source candidates remain skipped; rejection
and transport failures remain unavailable through the unchanged consumer logic.

**Metric ownership clarification:** `summary.lastLatencyMs` measures the complete
logical run; `health.lastLatencyMs` now belongs to the most recently recorded individual provider request
or health probe. Previously a two-attempt summary could write its combined elapsed
time to the provider health field. This intentional timing-granularity change follows
the new ownership; it is not a generation/probe timeout change. Content rejection
still does not mark a reachable provider unhealthy.

## Verification

- Baseline selected suites: 7 suites / 106 tests passed.
- Modified selected suites: 11 suites / 130 tests passed, including real HTTP/Nest DI,
  input blocks, invalid output, two-call limits, transport error classification,
  coalesced health checks and long generation versus short health deadlines.
- Existing randomized corpus: 60 source reasons replayed across old/new candidate
  extraction, exact prompt, JSON schema, all candidate selections and malformed output.
  The strict-TypeScript replay suite passed 61 tests, including transparency parity.
- Full backend suite: 139 suites / 1,837 tests passed. Lint, both TypeScript compiler
  paths, build and guideline checks passed.
- The task patch was applied and tested on a disposable copy, then rolled back:
  130 modified tests and 106 restored tests passed. All changed original hashes
  restored; all new source files removed. BSD patch requires `-E` for deleted files;
  an initial copy-only check exposed empty obsolete test files and was rerun with
  that option. The real workspace never contained those empty files.
- The pre-existing lockfile hash is unchanged. No source DB/ready summary/cache
  replacement, dependency installation, commit, PR or deployment was performed.

Detailed Korean design and literal commands are in
`_workspace/summary-harness/IMPLEMENTATION.md` and `VERIFICATION.txt`. Earlier factuality
limitations remain as recorded in the preceding evaluation; refactoring is not a
claim of improved population-wide summary accuracy.

## Subsequent final review

[Final review](final-review.md) intentionally changes extraction/filter behavior and adds 14 regressions. Earlier exact replay parity applies only to the refactor snapshot, not these later fixes. The fresh final holdout returns 18/20 source-faithful summaries and documents two remaining candidate-coverage gaps.
