# Step 14C — Acceptance Execution (GREEN)

## Roles

- Runner: executes the acceptance suite; never edits.
- Test author: reconciles the scenarios; fixes glue with a new `OK 14A`/`OK 14B` if needed.
- Implementer: not involved.

## Inputs
- `Acceptance Test Plan` from 14A and the implemented slice from 14B.
- Acceptance suite command from the domain config (`mvn test -Pacceptance` by default).
- Container runtime available when the suite needs Testcontainers.
- When the iteration has UI scope: the approved Visual Specs, the UI Technology Mapping and the `tools/ui-evidence` harness.

## Output contract
- Per-scenario GREEN evidence from the acceptance suite.
- Build `Scenario Reconciliation (14C)`: every `A-xx` from 14A with its feature file, `Executed = yes`, `Result = GREEN` and evidence.
- When the iteration has UI scope: a `UI Evidence (14C)` section with one real-browser capture per approved state under `05 Test/evidence/{iteration}/ui/`, plus `manifest.json` (commit, timestamp, viewport, states).
  - The harness runs against the running application. Its output is execution evidence; the mock/capture comparison is a separate mandatory step recorded below.
  - Hide development chrome (Vaadin dev-tools banner) before capturing.
  - The error state must be a real failure path, not a mock.
- When the iteration has UI scope: a `UI Visual Review (14C)` section with one row per captured state. Columns: `State | Mock | Capture | Mock size | Capture size | Verdict | Reviewer | Date | Notes`.
  - Open the approved PNG mock and the captured PNG for every state and compare them; `Mock` points to the approved PNG mock asset and `Capture` to the evidence PNG.
  - `Mock size` and `Capture size` record the real PNG dimensions (for example `1440x1024`) and must be equal; the validator checks both against the files.
  - `Verdict` is `MATCH` or `DIVERGENT`; `Reviewer` and `Date` (`YYYY-MM-DD`) are mandatory.
  - `MATCH` requires the capture to match the approved shell, composition, regions, tokens and state behaviour. Seed-data differences or frozen-contract deviations are recorded in `Notes` and do not by themselves make the state `DIVERGENT`. A layout, missing-region, token, action or responsive difference is `DIVERGENT`, routes to 14B, and blocks `OK 14C` until the implementation is corrected, re-captured and re-reviewed.
- RED scenarios are defects: route each one through the 14B TDD loop (failing test -> fix -> green), then re-run the suite.
- When the Iteration Plan enables `Code Quality` and 14C changes production or test glue files, repeat the read-only early changed-file check (`analyze_file_list`) for the touched files, filter to changed lines and block any new non-allowlisted `BUG`, `VULNERABILITY`, `SECURITY_HOTSPOT` or `CODE_SMELL` regardless of severity before `OK 14C`; if no code changed, record that the early check was not required. The final server gate remains mandatory at 14B and Iteration Verification.
- Update `Acceptance Test Plan` with defects found (RED evidence + resolution) and final execution evidence: acceptance command and full unit suite.
- Verify the feature baseline with `test_guard.py --features --verify`; any change blocks.
- Do not change an approved scenario to make it pass.

## Preconditions
- `OK 14B` approved with the implementation complete.
- Docker/Testcontainers available if the suite requires it; otherwise stop and report.
- When the iteration has UI scope: Docker, Node 22+, Chromium via Playwright and the dev seed available for `ui-evidence`.

## Rubric
- Every scenario in the iteration slice is GREEN, or has a documented defect with a route.
- The reconciliation table covers every `A-xx` and contains no `no`, `skip` or `RED`.
- The full unit suite also passes.
- Evidence is a command and its output, not a claim.

## Evidence required
- Acceptance command output with scenario and step counts.
- Reconciliation table and scenario counts: agreed vs executed.
- Feature guard OK; the orchestrator runs `gate.py --guard` for `OK 14C`.
- Full test suite output.
- When the iteration has UI scope: the `ui-evidence` command output, one PNG per approved state, `manifest.json` and the `UI Visual Review (14C)` table.
- Defect list with resolution.
- When Code Quality is enabled: early changed-file check evidence for files changed in 14C (or explicit not-required note when no code changed), including any blocking finding fixed or exact allowlist; `bridgeUnavailable` is recorded as skip/warning, never PASS.
- `OK 14C` request.

## Anti-patterns
- Declaring GREEN without running the suite.
- Editing scenarios to match the implementation.
- Hiding a RED scenario as "flaky" without evidence.
- A scenario that never appears in a feature file passing silently.
- The implementer editing features or tests to make the suite pass.
- Using the approved mocks as implementation evidence, or capturing the Vaadin dev-mode banner.
- Declaring a UI state captured when the harness produced no file for it.
- Filling `UI Visual Review` without opening each mock and capture, declaring `MATCH` with mismatched dimensions, or leaving `Reviewer`/`Date` empty.
