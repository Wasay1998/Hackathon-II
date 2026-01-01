# Skill: bug-reproduction-script
## Agent Owner: QA Agent

### Purpose
Automate the creation of a standalone Python script to reproduce a reported bug in the Todo App.

### When to use
- When a bug is identified during testing or reported by a user.
- Before attempting to fix a bug to ensure a clear "Red" state.
- To provide a deterministic way to verify the fix later.

### Inputs
- `bug_description`: Clearly articulated behavior versus expected behavior.
- `steps_to_reproduce`: Ordered list of actions to trigger the bug.
- `affected_component`: The specific module (e.g., `todo_logic.py`).

### Step-by-step process
1. **Analyze Input**: Identify the core logic or CLI command that triggers the failure.
2. **Setup Environment**: Mock necessary dependencies or initialize a temporary test database/file.
3. **Draft Script**: Write a Python script using `pytest` or standard `unittest` that:
   - Sets up the initial state.
   - Executes the reproduction steps.
   - Asserts the expected (correct) behavior, which should currently fail.
4. **Execution Check**: Run the script locally to confirm it fails as expected (Exit Code != 0).
5. **Output Generation**: Save the script to `tests/repro/bug_<id>_repro.py`.

### Output
- A valid, executable Python script that fails under current conditions.
- Path to the reproduction script.

### Failure Handling
- If the script passes (meaning the bug isn't reproduced), the skill must notify the user to clarify the steps or environment configuration.
- If dependencies are missing, the script must provide a clean error message detailing what is required.
