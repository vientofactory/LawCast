# Network-aware client read feedback

## Acceptance and scope

The user requested visible loading feedback for every UI that reads API data in the browser, including the home recorded-change illustration. Work starts from frontend5fb0ae5 on `codex/network-loading-feedback`. No API rate-limit, request cadence, cache policy, response format or write authorization changes are intended.

Acceptance: local initial skeleton or compact progress as appropriate; readable pending/slow/offline feedback; existing content/focus retained during refresh/append; no false empty values before first completion; existing error/429/retry behavior; reduced-motion support and polite status outside busy/hidden subtrees; no additional API calls.

## Source-backed inventory

| Read owner | Visible treatment |
| --- | --- |
| HomeChangeExample: change feed then matching detail | Two-column/stacked neutral comparison skeleton; visible local status; once-per-visit cadence preserved |
| RecentDiscussions: recent threads | Three flat neutral rows on first read; retain actual links/counts on refresh |
| NoticeDiscussions/ThreadListView: per-notice threads | Same list skeleton and local refresh status; never display zero before first data |
| NoticeChangeTimeline: first/open and append reads | Existing canonical RevisionHistorySkeleton retained; shared slow/offline status for both phases |
| ThreadDetailView: appended comments | Existing noninteractive comment skeleton retained; local shared status; loaded comments stay available |
| Discussion thread route: reload and quote-push configuration | Separate local progress, retained SSR thread and focus; no permission prompt or write introduced |
| Header's shared urgent read | Thin absolute nonblocking progress line and polite hidden status; no reserved empty urgent banner or header height change |
| SemanticEngineStatus: engine health | Existing compact dot/panel; neutral skeleton and shared panel status, no false healthy/zero state |
| Notices board: explicit keyword count | Compact spinner/status instead of an unexplained static label |
| WebPushConsentForm: config and current subscription/binding checks | Stable titled form area, neutral fields and shared status; permission/authorization flow preserved |
| Notice detail: archive export | Local progress alongside existing disabled export action, no invented percentage |
| System status: client invalidation | Existing SSR metrics retained; visible local revalidation status |
| Semantic search: client-triggered SvelteKit data load | Existing Open Signal animation retained, shared slow/offline message and busy result list |

Named client imports, `apiClient`, `fetch`, shared urgent reads and async route navigation were inspected. Server-only initial loaders are not converted to client fetching. Write-only webhook/comment forms already own submission feedback and are not redesigned. Unused legacy loading components are not expanded into a new framework.

## Ownership

`AsyncReadStatus.svelte` observes only pending lifetime, navigator online/offline events and a5-second timer. It issues no requests, retries, progress estimates or NetworkInformation API probes. Request truth still comes from the existing loaders; online is only a connectivity hint. Completion/unmount removes timers/listeners. Status is polite/atomic and placed outside busy regions.

`AsyncReadSkeleton.svelte` supplies two actual reused shapes: comparison and list. Neutral semantic colors, no placeholder controls and motion-safe pulse. Existing history/comment skeletons remain their own canonical shapes. Shared read-error retry spinners also honor reduced motion.

## Verification plan and evidence

Owning consumer fixture gets a dedicated strictly checked TypeScript spec, discovered only in its configured runner (default runner explicitly delegates this fixture-owned file). Tests cover desktop/touch, light/dark, reduced/normal motion, delayed reads, offline/online transitions, unchanged API counts, preserved link identity/focus, network errors, timeout, explicit429 retry, disposal and pending push configuration. Ready states execute the authoritative complete40-case responsive runner per affected URL; dedicated delayed-request fixtures verify transient loading/offline states separately. Existing public-template40-case audits and semantic-loading suites are reused rather than replaced.

Original-source copy fails the new skeleton contract as expected. Candidate results, exact commands, artifact hashes and independent-copy rollback will be recorded after actual execution. Full exact-source Svelte reviews currently have zero static errors; existing custom-style/runtime findings need browser review. This local implementation is not commit authorization: design snapshot/owner allowance refresh and the complete staged frontend gate remain mandatory if publication is subsequently requested.

## Investigation during verification

- The initial new429 test scoped to `home-example-error`, but the actual rate-limit branch intentionally renders `rate-limit-failure`; the selector was corrected without changing cooldown assertions.
- The canonical responsive runner correctly rejects `content-pending`. Frozen-request tests cannot use its ready-page certification. Full40-case ready audits remain authoritative; dedicated slow/offline/200% text fixtures separately verify transient states. The four failed unsupported frozen-state attempts are retained in logs, not treated as responsive passes.
- Push-state read failures previously hid the entire form when config was unknown, and retry could retain an old error. The owning form now retains the error plus an explicit retry, hides unverified controls, serializes state checks, reuses clearFeedback for recovery and preserves the server-disabled state. No permission prompt or new automatic retry is introduced.
- Consumer contract/motion/network/ready-layout suite:144 cases passed on the final source, including API request-count assertions and160 actual canonical responsive screenshots. A shell wrapper then used zsh's reserved `status` variable and stopped before the next stage; the Playwright report itself is successful. Subsequent stages use `result`, and no failed shell stage is claimed as an executed test stage.

- The existing unavailable-subscription regression assumed unverified switch controls remained visible after a failed initial status read. The form intentionally now exposes only the persistent read error and explicit read retry. The regression was updated at the owning fixture: it still asserts zero registration/unsubscription and now also asserts that unknown-state switches are absent after repeated read failures. No failure assertion or test discovery was removed.
- The first rollback sandbox lacked tracked dotfiles required by the existing unit tests. It was rebuilt from the complete baseline Git archive, overlaid with all23 candidate paths, then restored by the guarded rollback script. The restored copy passes78 unit tests and the original design snapshot check; the active workspace remains changed.

- WebKit-specific investigation: the document was visible and focused, and instrumented `refreshIfStale` logs confirmed that the30-second refresh actually ran. Changing clock setup alone did not fix the missed route. The owning route-controlled spec now blocks service workers in its test context, per Playwright's network-interception boundary; the single-case control passed and the full Firefox/WebKit26-case selection then passed. The product worker explicitly bypasses `/api/` and remains unchanged. Initial skeleton/offline assertions and request-count/focus invariants remain intact.

## Final verification

- Candidate source:23 frontend paths, including17 Svelte components/routes. All23 active files match the independently tested snapshot and packaged SHA256 manifest; all17 source-review hashes match. No diagnostic runtime edits remain.
- Final selected browser proof: consumer suite144 passed; semantic suite70 passed; UI behavior regression89 passed; complete public-template responsive suite14 passed; Firefox/WebKit network selection26 passed. Total343 passing cases, with no skips/retries/expected failures in those final reports. The89-case UI run and14-case audit run together cover the103-case selection; earlier failed combined runs remain explicitly failed evidence.
- Responsive runner artifacts:560 public-template PNGs plus160 client-read-ready PNGs are retained, totaling720 canonical cases. Transient delayed/offline states also cover320/768/1440 widths, both themes, motion preferences and200% text. Representative actual light/dark phone/tablet/desktop full-page captures were visually inspected.
- Frontend lint, Svelte check (0 errors/0 warnings), both strict TypeScript test compilers, native application check and78 Node unit tests passed. Root guideline checker reports0 violations. MCP reviews report0 static errors, not design approval.
- Baseline regression: the original source fails the new skeleton contract (exit1, expected). Independent rollback restores23 paths with original hashes, removes new files and passes78 original unit tests plus the original design snapshot check (exit0). Active source remains changed.
- Artifacts and exact command/input/result/exit evidence: `/private/tmp/lawcast-network-loading/VERIFICATION.txt`, `MODIFIED_FILE.tar.gz`, `DIFF_FILE.diff`, executable guarded `ROLLBACK.sh`, and per-file `HASHES.json` in the same directory. All claimed artifacts were reopened and verified.
- This remains local, uncommitted and undeployed. The selected proof does not replace `npm run test:e2e:all` on the exact staged source. The new61-component inventory needs fresh owner design review/snapshot allowances before any future commit; none were silently added.
