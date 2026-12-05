# Backend 3.4.1 release and deployment verification

## Release boundaries

The user authorized Draft promotion, squash merge, signed release publication and actual production deployment under the project workflow. The backend PR is262, source head3c8bd71, previous release backend-v3.4.0 at2addcbf. Only the backend root gitlink belongs in the root publication; unrelated existing memory WIP is preserved.

## Rollback behavior verified from deployment ownership

**HIGH:** A historical root gitlink alone is not a complete production code rollback with the current deploy workflows. Both service workflows execute `git submodule update --remote`, which selects each service's current remote main rather than retaining a historical root-pinned checkout. `.github/scripts/deploy-change-guard.sh` explicitly records the actual code submodule SHA in addition to the root SHA. The current release is consistent because its tag, service main and root pointer will all match; a rollback plan must preserve that consistency too.

The durable project-compliant rollback is a new signed backend revert feature PR, reviewed main squash, appropriately bumped patch version and maintainer-signed tag/Release, followed by a root pointer PR and a successful main-push deployment. Use backend-v3.4.0/2addcbf as the behavioral reference, not a claim that moving only the old root gitlink changes the running service. Do not force-move published tags or rewrite shared main/dev. Reverting code does not undo already appended events, user changes or delivered notifications; reverting the whole dependency set would also restore the previously repaired advisories and must be reviewed. No rollback is executed by this release request.

## Evidence

Local/remote publication, signing, pointer and runtime proof is retained under `_workspace/backend-deploy-20261204/`. The final release notes and root PR will distinguish a green PR from the actual main-push production deployment.

## Observed completion

Backend PR262 merged to fcd0bf72 with a separately verified GitHub platform signature. backend-v3.4.1 is a maintainer-PGP signed annotated tag (object63668db1), with matching remote object/target and verified release notes. Root pointer-only PR96 merged to e49adbdd; its authored commitcae0614 is maintainer-signed and the squash is GitHub platform-verified. Root main push run47272669345 succeeds across the entire CI gate and both production jobs. Semantic code is unchanged and its deployment guard exits early. Backend records root=e49adbddfa4e/backend=fcd0bf72fac0, verifies Node24.22.1 and both compiled workers, and serves version3.4.1/healthhealthy through the public API (previously3.4.0). Published release/PR bodies include the real run and runtime proof and pass saved-readback validation.

backend/frontend remain on synchronized dev; semantic remains main; unrelated pre-existing WIP bytes are preserved. Root main's protection API returns404 Branch not protected; no unapproved protection change is bundled with deployment. The actual PR/CI procedure was followed voluntarily and the approved backend required gate remains intact. Copy-only pointer rollback is verified, distinct from the durable code-rollback procedure described above.
