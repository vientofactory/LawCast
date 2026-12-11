#!/usr/bin/env bash
# Exercise the completion gate with isolated repositories, never the real workspace.
set -euo pipefail
export LC_ALL=C
checker="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)/check-deployment-worktrees.sh"
scratch="$(mktemp -d)"
scratch="$(cd -- "$scratch" && pwd -P)"
trap 'rm -rf -- "$scratch"' EXIT
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_NAME=Fixture GIT_AUTHOR_EMAIL=fixture@example.test
export GIT_COMMITTER_NAME=Fixture GIT_COMMITTER_EMAIL=fixture@example.test
root="$scratch/workspace with spaces"
mkdir -p "$root"
init_repo() {
  git init -q "$1"
  git -C "$1" -c commit.gpgsign=false commit --allow-empty -qm fixture
}
expect() {
  local expected="$1" label="$2" result=0
  "$checker" "$root" > "$scratch/output" 2>&1 || result=$?
  if [[ "$result" != "$expected" ]]; then
    cat "$scratch/output"
    printf 'FAIL %s: expected=%s actual=%s\n' "$label" "$expected" "$result"
    exit 1
  fi
  printf 'PASS %s exit=%s\n' "$label" "$result"
}
init_repo "$root"
expect 0 'clean root'
printf 'content\n' > "$root/tracked.txt"
expect 1 'untracked file'
git -C "$root" add tracked.txt
expect 1 'staged file'
git -C "$root" -c commit.gpgsign=false commit -qm tracked
printf 'changed\n' >> "$root/tracked.txt"
expect 1 'unstaged file'
git -C "$root" -c commit.gpgsign=false commit -qam changed
printf 'independent/\n' >> "$root/.git/info/exclude"
mkdir "$root/independent"
init_repo "$root/independent"
expect 0 'ignored independent repository'
printf 'wip\n' > "$root/independent/untracked.txt"
expect 1 'dirty ignored independent repository'
rm "$root/independent/untracked.txt"
linked="$scratch/external linked worktree"
git -C "$root/independent" worktree add -qb linked "$linked"
expect 0 'external linked worktree'
grep -F 'external\ linked\ worktree' "$scratch/output" > /dev/null
printf 'wip\n' > "$linked/untracked.txt"
expect 1 'dirty external linked worktree'
# Inventory must continue after a dirty result and still report the independent repo.
printf 'root wip\n' > "$root/untracked.txt"
expect 1 'continues after dirty root'
grep -F 'independent HEAD=' "$scratch/output" > /dev/null
rm "$root/untracked.txt" "$linked/untracked.txt"
rm -rf "$linked"
expect 1 'missing linked worktree'
mkdir "$linked"
expect 1 'replaced linked worktree'
git -C "$root/independent" worktree prune
rmdir "$linked"
mkdir "$root/unborn"
git init -q "$root/unborn"
printf 'unborn/\n' >> "$root/.git/info/exclude"
expect 1 'unborn repository'
rm -rf "$root/unborn"
mkdir "$root/broken"
printf 'gitdir: missing\n' > "$root/broken/.git"
printf 'broken/\n' >> "$root/.git/info/exclude"
expect 1 'broken Git marker'
rm -rf "$root/broken"
init_repo "$scratch/submodule-source"
git -C "$root" -c protocol.file.allow=always submodule add -q "$scratch/submodule-source" module
git -C "$root" -c commit.gpgsign=false commit -qam submodule
expect 0 'initialized matching submodule'
git -C "$root/module" -c commit.gpgsign=false commit --allow-empty -qm mismatch
expect 1 'mismatched submodule pointer'
git -C "$root" add module
git -C "$root" -c commit.gpgsign=false commit -qm pointer
git -C "$root" submodule --quiet deinit -f module
expect 1 'uninitialized submodule'
printf 'PASS all deployment-worktree fixtures\n'
