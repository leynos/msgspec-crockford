# Developers' guide

This guide records the repository's build and CI arrangements for contributors.

## Cognitive complexity

Cognitive complexity is gated by Whitaker, not by Clippy. Clippy's
`cognitive_complexity` scores code after macro expansion, so it counts
branching a macro generated, and nothing in this repository enables it.
Whitaker's experimental `macro_aware_cognitive_complexity` gates it at
`max_complexity = 9`, CodeScene's ceiling. `pycrockford_rs/dylint.toml` opts in
with `experimental = ["macro_aware_cognitive_complexity"]` in its `[whitaker]`
table, and `make lint-rust` runs Whitaker from that directory with
`-D warnings`, so a finding fails the build. Fix a finding by extracting named
helpers, never by raising the threshold. A Whitaker suite installed before the
lint existed (v0.2.12 or earlier) does not register it and silently leaves the
gate inactive, so rerun `whitaker-installer` to refresh the suite after
updating a checkout.

## Docstring coverage

`make lint-python` first runs `make interrogate`, which needs `uv` and fails on
any Python definition it scans under `$(INTERROGATE_TARGETS)` (the package, the
Sphinx configuration, the extension's tests, the scripts and the extension's
type stub) without a docstring. It passes `--ext pyi`, because interrogate
otherwise measures `.py` files only. It also fails on any `MISSED` row, because
interrogate rounds its percentage to one decimal and so can pass a lone gap in
a sufficiently large codebase. Interrogate 1.7.0 skips a path whose first
component below a target begins with `.tox`, `.venv`, `venv`, `.git` or `.hg`;
`msgspec_crockford/unittests/test_interrogate_gate.py` fails if a tracked
Python file sits at such a name, or in a directory of that name, directly under
a target, and asserts the rest of the wiring. Add a new Python directory to
`INTERROGATE_TARGETS`.

## CodeScene coverage publication

Main owns CodeScene (CV-005). Nothing a pull request can start talks to
CodeScene or holds its credential.

- **Pull requests** (`.github/workflows/ci.yml`) run the suite once, under
  coverage, and ratchet it with the shared `generate-coverage` action, which
  detects the mixed Rust and Python project from `pyproject.toml` and
  `pycrockford_rs/Cargo.toml`. The report is not uploaded anywhere.
- **Main** (`.github/workflows/coverage-main.yml`) is the one publisher. It
  runs on each push to `main` (and on manual dispatch), in the `codescene`
  environment whose deployment policy admits `main` alone. It generates the
  same coverage, writes the ratchet baseline that pull requests compare
  against, and uploads through the shared `upload-codescene-coverage` action.
  With no `CS_ACCESS_TOKEN` in the environment, the shared action records a
  skipped upload and the run still succeeds, so the publisher works before a
  CodeScene project exists.
- **Known exception.** Merges made with `GITHUB_TOKEN`, such as Dependabot
  automerge, fire no push event, so they reach the publisher only through a
  later push or a manual dispatch. A manual dispatch uploads coverage but does
  not save the ratchet baseline, which the shared action writes only on a push
  to `main`; pull requests keep comparing against the older baseline until a
  later push advances it.

The `generate-coverage` selection in both workflows must match field for field
(format, Cargo manifest and interpreter), and `.github/cv005.toml` names the
interpreter.

### The CV-005 contract check

`make test-workflow-contracts` runs the shared `cv005-contracts` checker
against this repository's workflows. `make all` includes it, and CI runs it.
The checker is fetched from the `leynos/shared-actions` commit named by
`CV005_CONTRACTS_REF` in the `Makefile`, so the first run needs network access.
Always pin a full 40-character commit: a fix to the contract arrives as a pin
bump, never as a local copy of the rules. The command exits 0 when every clause
holds, 1 with one `clause: message` line per violation, and 2 when the tree or
the configuration cannot be read.

## YAML lint

`make lint` runs `make yamllint` and `make actionlint` as prerequisites.
`make yamllint` runs `yamllint --strict` over every tracked `.yml` and `.yaml`
file, reading `.yamllint.yml`, which extends the estate base
`.yamllint-estate.yml` (a verbatim copy of the concordat canon; do not edit
it). The base ignores Helm chart templates (`**/charts/**/templates/`), so a
tracked file there is passed to yamllint but not checked, and a local `ignore`
in `.yamllint.yml` replaces that entry rather than adding to it. Run it from
the repository root, because yamllint resolves `extends` against the current
directory. `make actionlint` checks the GitHub Actions workflows, accepting the
runner labels in `.github/actionlint.yaml`, and runs ShellCheck over their
`run:` scripts when it is on `PATH`.

Install the tools locally at the versions CI uses:
`uv tool install yamllint==1.38.0`, and the `actionlint` 1.7.12 and
`shellcheck` 0.11.0 release binaries (a package manager's builds can differ and
change what the lint reports). CI installs the same pinned versions with the
`install-yaml-lint` action of `leynos/shared-actions` before it runs
`make lint`. The `YAMLLINT` and `ACTIONLINT` variables name the commands when
they are not on `PATH`.

## Running uv through the helper

Every `uv` call in the Makefile goes through `scripts/uv_gate.py`, a copy of
the helper in
[shared-actions](https://github.com/leynos/shared-actions/tree/main/uv_gate),
with two exceptions, which do not use the helper: the spelling baseline
requires typos-config-builder at a release tag to be called directly; and
`uv build` builds release artefacts in its own environment. The helper cleans
the environment, uses the global uv cache, runs offline first, and goes online
at most once, only when uv proves a cache entry, a managed Python or a Git
source is missing. The copy is vendored byte for byte and is never edited in
place: the concordat `uv-gate-baseline` rule audits its digest, so the
repository's file-length and scripting-stack conventions do not apply to it,
and Ruff excludes it. `make prepare` installs the locked environment, and every
gate that runs the project depends on it. A caller's `UV=/path/to/uv` is
honoured by putting that uv's directory on `PATH`, so the executable must be
named `uv`. A Git-sourced tool that is not cached yet needs uv 0.11.28 or
newer; with an older uv, running the tool once with `uvx` warms the cache.
`uv.lock` changes only through a manual `uv lock`; the gates never change it.

`make build-release` builds the source distribution and wheel with `uv build`,
which fetches the build backend into its own environment, so it needs no
`build` package in the lock.

CI installs `mbake` 1.4.6 with `uv tool install` before it validates the
Makefile. The Makefile exports `PYO3_USE_ABI3_FORWARD_COMPATIBILITY=1` to every
recipe, so that PyO3 builds against interpreters newer than it knows.

## Mutation testing

`.github/workflows/mutation-testing.yml` runs mutmut daily over what changed,
and over everything when started by hand, through the shared `shared-actions`
workflow. It is informational: a surviving mutant points at a test gap and
blocks nothing.
