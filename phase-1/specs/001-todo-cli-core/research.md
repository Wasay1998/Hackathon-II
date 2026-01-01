# Research: Todo CLI Core

## Decisions

### 1. CLI Framework: `argparse` vs `click`
- **Decision**: Use `argparse` from the Python Standard Library.
- **Rationale**:
  - Strictly follows the Constitution's "No external dependencies" rule if possible, or "Standard Library only".
  - `argparse` is robust, built-in, and perfectly suited for a Phase-1 CLI.
- **Alternatives considered**:
  - `click`: Rejected due to requirement for external package installation.
  - `sys.argv`: Rejected as it's too primitive for structured command/sub-command handling (add, list, etc.).

### 2. Package Structure
- **Decision**: Flat package structure under `src/`.
- **Rationale**:
  - Simplicity over completeness.
  - Facilitates easy imports without complex path management in Phase-1.
- **Structure**:
  - `todo.py`: Entry point.
  - `core/`: Logic and in-memory storage.

### 3. Data Representation
- **Decision**: List of Dictionaries or Data Classes.
- **Rationale**:
  - Python 3.13 `dataclasses` provide type safety and readability without external bloat.
- **Alternatives considered**:
  - Simple dictionaries: Rejected in favor of slightly better structure with dataclasses.

## Best Practices
- Use `argparse` sub-commands for clean `todo add`, `todo list` syntax.
- Implement a clear "Service" layer to separate CLI parsing from todo logic.
- Ensure all outputs are sent to `stdout` and errors to `stderr`.
