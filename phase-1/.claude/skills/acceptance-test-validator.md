# Skill: acceptance-test-validator
## Agent Owner: QA Agent

### Purpose
Verify that a implemented feature meets all Acceptance Criteria (AC) defined in the feature specification.

### When to use
- After a developer marks a task or feature implementation as complete.
- During the `/sp.implement` phase to validate individual tasks.

### Inputs
- `spec_path`: Path to the `specs/<feature>/spec.md` or `tasks.md`.
- `feature_name`: The name of the feature to validate.

### Step-by-step process
1. **Read Specification**: Extract all Acceptance Criteria from `specs/<feature>/spec.md`.
2. **Execute Tests**: Run the relevant test suite (e.g., `pytest tests/<feature>`).
3. **Manual CLI Verification**: Perform the CLI commands specified in the AC to verify real-world behavior.
4. **Result Comparison**: Map test results and CLI output against each individual AC.
5. **Score Generation**: Generate a status report (PASS/FAIL) for each AC.

### Output
- A markdown validation report in `specs/<feature>/validation_report.md`.
- List of failed ACs with specific error logs/outputs.

### Failure Handling
- If the specification is missing ACs, the skill will stop and prompt the user to run `/sp.specify` or `/sp.clarify`.
- If tests cannot run due to environment errors, report the specific infrastructure failure.
