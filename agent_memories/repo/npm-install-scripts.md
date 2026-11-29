# npm install-script approvals

## Reviewed package policies (2026-11-27)

Local npm 12.2.0 blocks dependency install scripts without `package.json#allowScripts` entries. Successful `npm i` exit status alone does not prove that native installers or browser downloads ran.

- Frontend explicitly approves pinned esbuild 0.28.2, workerd 1.20261104.1 and optional macOS fsevents 2.3.3. These installers own platform-binary setup/validation.
- Backend preserves existing native approvals, replaces stale Puppeteer 22.15.0 approval with 25.16.0, approves protobufjs 7.6.6 compatibility checking, and explicitly denies Scarf installation telemetry.
- Review and update pins when dependencies change. Do not use blanket approvals, disable script checks or replace the CI npm 11.13.0 pin merely to suppress local warnings.
- Run a real `npm install` with npm 11.13.0 after manifest changes and inspect the lockfile. Both lockfiles remained byte-identical in this correction; npm 12 installs also passed without unreviewed-script warnings.
- Puppeteer 25's `executablePath()` is asynchronous. Await it in runtime probes.
- Puppeteer's installer can print download failures while `npm rebuild` exits 0. Inspect output and verify executables. Preserve an incomplete single-version cache before retrying; do not clear every installed browser.

Evidence and original-manifest snapshots: `_workspace/npm-install-scripts-20261127/VERIFICATION.txt`. Existing discussion UI edits remain separate and uncommitted.
