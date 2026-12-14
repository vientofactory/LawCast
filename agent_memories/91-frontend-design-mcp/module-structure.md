# MCP Module Structure

## Ownership and compatibility

The 2026-12-12 refactor preserves the existing `codex/rule-based-validation` branch and all prior uncommitted design/cursor work. Frontend source, its vendored MCP archive and its lockfile are untouched by this follow-up. MCP remains the pending 0.7.0 package; no commit, publication or deployment is included.

Internal TypeScript modules now live under four responsibilities:

| Directory | Owner |
| --- | --- |
| `frontend-mcp/src/entrypoints/` | CLI arguments/output/exit codes and MCP stdio/tool/resource/prompt wiring |
| `frontend-mcp/src/design/` | Catalog queries, bundled policy loading, current-source snapshot collection and shared design/review data contracts |
| `frontend-mcp/src/validation/` | Svelte/CSS/Tailwind checks, static dividers, project debt accounting, syntax subjects and review evidence |
| `frontend-mcp/src/browser/` | Rendered cursor/layout auditors and fixed responsive runner |

`src/cli.js` and `src/server.js` remain thin compatibility launchers. Existing npm commands, both bin paths, all nine MCP tools and the three public browser subpath exports remain stable. Internal imports, script references, fixture launch paths, package export targets and active policy evidence links now point to their actual owners. There are no compatibility re-export chains or new aliases/dependencies.

Bundled JSON and manifest URLs account for the additional directory level and remain relative to compiled modules, not the caller's working directory. The snapshot script's output-root logic stays unchanged. `prebuild` uses Node's filesystem API to remove only generated `dist/` before TypeScript compilation, preventing obsolete flat JavaScript/declaration outputs from entering packages after moves.

See [the architecture guide](../../frontend-mcp/docs/architecture.md) for the module tree and dependency directions. Root `design/` is bundled data, while `src/design/` is its implementation; do not regenerate approval catalogs as part of structural refactoring.

## Verification

Before refactoring, 101 MCP tests passed. The same 101 tests pass after relocation, and four public-export/launcher compatibility regressions bring the final suite to 105 passes. Strict TypeScript, Prettier and root guidelines pass.

The complete current frontend project CLI JSON is byte-identical before and after. Its existing exit status remains 1 because four independent review tasks remain open; mechanical checks still pass. This refactor does not approve or conceal those tasks. Browser function-source digests for layout, cursor and responsive audit, and all 40 fixed matrix cases, are unchanged.

A real packed tarball contains the categorized compiled modules and no obsolete flat compiled entries. An unrelated consumer working directory successfully resolves all three public browser exports, type-checks their published declarations, reproduces the entire baseline CLI JSON and starts the actual packed stdio server. Fresh SDK discovery finds all nine tools, source-backed project review preserves the same state and the cursor negative control still fails. A deliberately injected obsolete compiled module disappears on the next normal build.

Original hashes, complete source archives, move map, diff and independent-copy rollback are retained under ignored `_workspace/mcp-structure/`. Rollback restores the original flat modules only in the marked independent copy; the working MCP remains categorized. See its `VERIFICATION.txt` for literal commands and final rollback results.


## Completion

The independent rollback completed successfully: all 101 original tests pass, and restored CLI output matches the baseline byte-for-byte with the same exit 1/four pending review tasks. The working tree retains categorized modules. The modified source archive, diff, verification record and executable guarded rollback were reopened; archive members match actual source, package manifest, regression test and architecture guide. No source or package change followed the passing 105-test run.
