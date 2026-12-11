#!/usr/bin/env bash
# Verify every workspace repository and its linked worktrees without changing them.
set -uo pipefail
export LC_ALL=C
export GIT_OPTIONAL_LOCKS=0

if (( $# > 1 )); then
  printf 'Usage: %s [workspace-root]\n' "$0" >&2
  exit 2
fi
root="${1:-$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)}"
if ! root="$(cd -- "$root" && pwd -P)"; then exit 2; fi
scratch="$(mktemp -d)" || exit 2
trap 'rm -rf -- "$scratch"' EXIT
failed=0
checked=0
seen=()

error() {
  printf 'ERROR %q %s\n' "$1" "$2"
  failed=1
}

check_repository() {
  local repo="$1" field worktree previous duplicate head status common
  if ! git -C "$repo" rev-parse --show-toplevel > "$scratch/toplevel"; then
    error "$repo" 'repository inaccessible'
    return
  fi
  if [[ "$(cat "$scratch/toplevel")" != "$repo" ]]; then
    error "$repo" 'not a repository root'
    return
  fi
  if ! common="$(git -C "$repo" rev-parse --path-format=absolute --git-common-dir)"; then
    error "$repo" 'Git common directory unavailable'
    return
  fi
  if ! git -C "$repo" worktree list --porcelain -z > "$scratch/worktrees"; then
    error "$repo" 'worktree inventory failed'
    return
  fi
  local found=0
  while IFS= read -r -d '' field; do
    [[ "$field" == 'worktree '* ]] || continue
    found=1
    worktree="${field#worktree }"
    # Git may list an absorbed submodule's primary worktree as its common Git dir.
    # Resolve core.worktree through Git rather than treating that metadata as a checkout.
    if [[ "$worktree" == "$common" ]]; then
      if ! worktree="$(git --git-dir="$common" rev-parse --show-toplevel)"; then
        error "$repo" 'primary worktree unavailable'
        continue
      fi
    fi
    duplicate=0
    for previous in "${seen[@]}"; do
      if [[ "$previous" == "$worktree" ]]; then duplicate=1; break; fi
    done
    (( duplicate )) && continue
    seen+=("$worktree")
    checked=$((checked + 1))
    if ! git -C "$worktree" rev-parse --show-toplevel > "$scratch/toplevel" ||
      [[ "$(cat "$scratch/toplevel")" != "$worktree" ]]; then
      error "$worktree" 'worktree inaccessible or replaced'
      continue
    fi
    if ! git -C "$worktree" submodule status --recursive > "$scratch/submodules"; then
      error "$worktree" 'submodule inventory failed'
    elif grep -Eq '^[-+U]' "$scratch/submodules"; then
      error "$worktree" 'uninitialized, mismatched or conflicted submodule'
      cat "$scratch/submodules"
    fi
    if ! head="$(git -C "$worktree" rev-parse --verify HEAD)"; then
      error "$worktree" 'HEAD unavailable'
      continue
    fi
    if ! status="$(git -C "$worktree" status --porcelain=v1 --untracked-files=all --ignore-submodules=none)"; then
      error "$worktree" 'status failed'
      continue
    fi
    if [[ -n "$status" ]]; then
      printf 'DIRTY %q HEAD=%s\n%s\n' "$worktree" "$head" "$status"
      failed=1
    else
      printf 'CLEAN %q HEAD=%s\n' "$worktree" "$head"
    fi
  done < "$scratch/worktrees"
  if (( ! found )); then error "$repo" 'empty worktree inventory'; fi
}

# Include the root even if its Git metadata is missing or broken.
check_repository "$root"
# Git markers identify submodules, independent checkouts and linked worktrees.
# Prune Git internals, but do not exclude ignored workspace repositories.
if ! find "$root" -name .git -print0 -prune > "$scratch/markers"; then
  error "$root" 'repository discovery failed'
fi
if ! sort -z "$scratch/markers" > "$scratch/sorted-markers"; then
  error "$root" 'repository ordering failed'
fi
while IFS= read -r -d '' marker; do
  repo="${marker%/.git}"
  [[ "$repo" == "$root" ]] && continue
  check_repository "$repo"
done < "$scratch/sorted-markers"
if (( failed )); then
  printf 'RESULT FAIL worktrees=%s\n' "$checked"
  exit 1
fi
printf 'RESULT CLEAN worktrees=%s\n' "$checked"
