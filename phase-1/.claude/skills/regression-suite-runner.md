# Skill: regression-suite-runner
## Agent Owner: QA Agent

### Purpose
Ensure that new changes have not broken existing functionality by running the full project test suite and comparing against previous baselines.

### When to use
- Before merging any Pull Request.
- After complex refactoring.
- As the final check in a CI/CD-like workflow within the local environment.

### Inputs
- `baseline_report` (optional): Path to the last successful test run report.

### Step-by-step process
1. **Discover Tests**: Identify all test files in the `tests/` directory.
2. **Execute Full Suite**: Run `pytest --verbose` on the entire project.
3. **Analyze Impact**:
   - Check for new failures in existing modules.
   - Compare execution time against baseline (if provided) to detect performance regressions.
4. **Log Results**: Capture standard output and standard error for any failing tests.
5. **Certification**: If all tests pass, provide a "Ready to Merge" certification.

### Output
- A consolidated test execution summary.
- Exit Status: 0 (Success) or 1 (Regression Detected).

### Failure Handling
- If any test fails, the skill provides a `git diff` of the relevant files to help the developer identify the breaking change.
- If no tests are found, it warns that the project lacks coverage and suggests creating initial tests.
