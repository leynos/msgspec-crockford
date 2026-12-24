# Assistant Instructions

## Code Style and Structure

- **Code is for humans.** Write your code with clarity and empathy—assume a
  tired teammate will need to debug it at 3 a.m.
- **Comment *why*, not *what*.** Explain assumptions, edge cases, trade-offs,
  or complexity. Don't echo the obvious.
- **Clarity over cleverness.** Be concise, but favour explicit over terse or
  obscure idioms. Prefer code that's easy to follow.
- **Use functions and composition.** Avoid repetition by extracting reusable
  logic. Prefer generators or comprehensions to imperative repetition when
  readable.
- **Name things precisely.** Use clear, descriptive variable and function
  names. For booleans, prefer names with `is`, `has`, or `should`.
- **Structure logically.** Each file should encapsulate a coherent module.
  Group related code (e.g., models + utilities + fixtures) close together.
- **Group by feature, not layer.** Colocate views, logic, fixtures, and helpers
  related to a domain concept rather than splitting by type.
- **Document public APIs comprehensively.** Public functions, classes, and
  methods must have comprehensive NumPy-style docstrings, including clear
  examples that demonstrate usage and outcome where appropriate.
- **Keep private helper docstrings concise.** Prefer single-line docstrings for
  private helpers. When a private helper needs an explanatory paragraph,
  inspect whether that need exposes conflated responsibilities, an unclear
  command/query boundary, or another CQRS or cohesion failure:
  - Split the helper when it performs distinct query and command
    responsibilities or combines unrelated concerns.
  - Extract a focused helper when doing so makes the invariant or boundary
    local and simpler.
  - Keep the helper intact when its responsibility is cohesive and the
    explanation documents an unavoidable local constraint; retain the
    paragraph in that case.
- **Structure private helper docstrings selectively.** Use structured
  NumPy-style sections for private helpers only when they describe non-obvious
  behaviour.
- **Keep test documentation meaningful.** Test documentation should omit
  examples that only restate the test logic.

## Documentation Maintenance

- **Reference:** Use the markdown files within the `docs/` directory as a
    knowledge base and source of truth for project requirements, dependency
    choices, and architectural decisions.
- **Update:** When new decisions are made, requirements change, libraries are
    added/removed, or architectural patterns evolve, **proactively update** the
    relevant file(s) in the `docs/` directory to reflect the latest state.
    Ensure the documentation remains accurate and current.

## Guidelines for Code Changes & Testing

When implementing changes, adhere to the following testing procedures:

- **New Functionality:**
  - Implement unit tests covering all new code units (functions, components,
    classes). Implement tests **before** implementing the unit.
  - Implement behavioural tests that verify the end-to-end behaviour of the new
    feature from a user interaction perspective.
  - Ensure both unit and behavioural tests pass before considering the
    functionality complete.
- **Bug Fixes:**
  - Before fixing the bug, write a new test (unit or behavioural, whichever is
    most appropriate) that specifically targets and reproduces the bug. This
    test should initially fail.
  - Implement the bug fix.
  - Verify that the new test now passes, along with all existing tests.
- **Modifying Existing Functionality:**
  - Identify the existing behavioural and unit tests relevant to the
    functionality being changed.
  - **First, modify the tests** to reflect the new requirements or behaviour.
  - Run the tests; they should now fail.
  - Implement the code changes to the functionality.
  - Verify that the modified tests (and all other existing tests) now pass.
- **Refactoring:**
  - Identify or create a behavioural test that covers the functionality being
    refactored. Ensure this test passes **before** starting the refactor.
  - Perform the refactoring (e.g., extracting logic into a new unit).
  - If new units are created (e.g., a new function or component), add unit
    tests for these extracted units.
  - After the refactor, ensure the original behavioural test **still passes**
    without modification. Also ensure any new unit tests pass.

## Change Quality & Committing

- **Atomicity:** Aim for small, focused, atomic changes. Each change (and
  subsequent commit) should represent a single logical unit of work.
- **Quality Gates:** Before considering a change complete or proposing a
  commit, ensure it meets the following criteria:
  - For Python files:
    - **Testing:** Passes all relevant unit and behavioural tests according to
      the guidelines above.
    - **Linting:** Passes lint checks (`ruff check` or integrated editor
      linting).
    - **Formatting:** Adheres to formatting standards (`ruff format` or
      integrated editor formatting).
    - **Typechecking:** Passes type checking (`pyright` or integrated editor
      type checking).
  - For TypeScript files:
    - **Testing:** Passes all relevant unit and behavioural tests according to
      the guidelines above.
    - **Linting:** Passes lint checks (`biome check .` or integrated editor
      linting).
    - **Formatting:** Adheres to formatting standards (`biome check --apply .`
      or integrated editor formatting).
    - **TypeScript Compilation:** Compiles successfully without TypeScript
      errors (`tsc --noEmit`).
  - For Rust files:
    - **Testing:** Passes all relevant unit and behavioural tests according to
      the guidelines above.
    - **Linting:** Passes lint checks (`cargo clippy` or integrated editor
      linting).
    - **Formatting:** Adheres to formatting standards (`cargo fmt` or integrated
      editor formatting).
  - For Markdown files (`.md` only):
    - **Formatting:** Adheres to formatting standards (`make fmt`, which runs
      `mdtablefix` and `markdownlint-cli2 --fix`). Install `mdtablefix` 0.6.1
      with `cargo install --locked mdtablefix --version 0.6.1` and
      `markdownlint-cli2` with `bun install -g markdownlint-cli2` (or `npm
      install -g markdownlint-cli2`); this replaces the previous
      `mdformat-all` wrapper.
    - **Linting:** Passes lint checks (`markdownlint filename.md` or integrated
      editor linting).
    - **Mermaid diagrams:** Passes validation using nixie (`nixie filename.md`)
- **Committing:**
  - Only changes that meet all the quality gates above should be committed.
  - Write clear, descriptive commit messages summarizing the change, following
    these formatting guidelines:
    - **Imperative Mood:** Use the imperative mood in the subject line (e.g.,
      "Fix bug", "Add feature" instead of "Fixed bug", "Added feature").
    - **Subject Line:** The first line should be a concise summary of the change
      (ideally 50 characters or less).
    - **Body:** Separate the subject from the body with a blank line. Subsequent
      lines should explain the *what* and *why* of the change in more detail,
      including rationale, goals, and scope. Wrap the body at 72 characters.
    - **Formatting:** Use Markdown for any formatted text (like bullet points or
      code snippets) within the commit message body.
  - Do not commit changes that fail any of the quality gates.

## Refactoring Heuristics & Workflow

- **Recognizing Refactoring Needs:** Regularly assess the codebase for
  potential refactoring opportunities. Consider refactoring when you observe:
  - **Long Methods/Functions:** Functions or methods that are excessively long
    or try to do too many things.
  - **Duplicated Code:** Identical or very similar code blocks appearing in
    multiple places.
  - **Complex Conditionals:** Deeply nested or overly complex `if`/`else` or
    `switch` statements (high cyclomatic complexity).
  - **Large Code Blocks for Single Values:** Significant chunks of logic
    dedicated solely to calculating or deriving a single value.
  - **Primitive Obsession / Data Clumps:** Groups of simple variables (strings,
    numbers, booleans) that are frequently passed around together, often
    indicating a missing class or object structure.
  - **Excessive Parameters:** Functions or methods requiring a very long list
    of parameters.
  - **Feature Envy:** Methods that seem more interested in the data of another
    class/object than their own.
  - **Shotgun Surgery:** A single change requiring small modifications in many
    different classes or functions.
- **Post-Commit Review:** After committing a functional change or bug fix (that
  meets all quality gates), review the changed code and surrounding areas using
  the heuristics above.
- **Separate Atomic Refactors:** If refactoring is deemed necessary:
  - Perform the refactoring as a **separate, atomic commit** *after* the
    functional change commit.
  - Ensure the refactoring adheres to the testing guidelines (behavioural tests
    pass before and after, unit tests added for new units).
  - Ensure the refactoring commit itself passes all quality gates.

## Rust Development Guidelines

This repository is written in part using Rust and uses Cargo for building and
dependency management. Contributors should follow these best practices when
working on the project:

1. **Run `cargo fmt` and `cargo clippy`** before committing to ensure
   consistent code style and catch common mistakes.
2. **Write unit tests** for new functionality. Run `cargo test` in both the
   root crate and the `validator` crate.
3. **Document public APIs** using Rustdoc comments (`///`) so documentation can
   be generated with `cargo doc`.
4. **Prefer immutable data** and avoid unnecessary `mut` bindings.
5. **Handle errors with the `Result` type** instead of panicking where feasible.
6. **Use explicit version ranges** in `Cargo.toml` and keep dependencies
   up-to-date.
7. **Avoid unsafe code** unless absolutely necessary and document any usage
   clearly.
8. **Keep functions small and focused**; if a function grows too large,
   consider splitting it into helpers.
9. **Commit messages should be descriptive**, explaining what was changed and
   why.
10. **Check for `TODO` comments** and convert them into issues if more work is
    required.
11. **Validate Markdown Mermaid diagrams** with `nixie <paths>` before
    submitting documentation changes.

- **No cold compilation in tests.** A running test must never pay for a cold
  dependency build. If a test starts its own Cargo or compiler build (through
  `trybuild`, for example), a warm-up step must fill the target directory that
  build uses before the timed suite starts, with that build's own features,
  compiler flags, target and profile. Add the test to the repository's warm-up
  step, or create one if there is none. Do not raise a timeout, add a retry or
  rerun the suite to get past a cold build.
- **No online Cargo installations in tests.** Tests must not run `cargo install`
  or `cargo binstall` against a registry or any other network source, nor
  download tools or crates in any other way. Install the tools a test needs
  before the suite, at a pinned version, and run nested Cargo commands with
  `--offline` against dependencies that `cargo fetch --locked` has already
  fetched. Tests of installation logic must use a stand-in for the installer.

These practices will help maintain a high-quality codebase and make
collaboration easier.

## Python Development Guidelines

See `.rules/python-*.mdc for guidance on Python development.

<!-- typos-config-builder:agents-md:start -->

## Spelling

- `make spelling` runs the pinned `typos-config-builder gate`, which
  regenerates `typos.toml` from the shared en-GB-oxendict dictionary and
  `typos.local.toml`, then checks spelling and the shared phrase corrections.
- `typos.toml` is generated: never edit it by hand. Put narrow
  repository-specific exceptions in `typos.local.toml`, as exact or full-line
  patterns rather than bare accepted words.
- When `make spelling` changes `typos.toml`, commit the regenerated file. If
  the change is unrelated to your work, commit it in a separate base pull
  request and stack your branch on it, so each review diff stays focused.

<!-- typos-config-builder:agents-md:end -->
