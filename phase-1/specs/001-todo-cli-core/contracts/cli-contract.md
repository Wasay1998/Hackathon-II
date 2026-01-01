# CLI Contract: Todo CLI Core

## Command Structure

The application is invoked via the `todo` command.

### `add <description>`
- **Input**: String description.
- **Output**: Success message with assigned ID.
- **Error**: Error if description is empty.

### `list`
- **Input**: None.
- **Output**: Tabular list of tasks showing ID, Status, and Description.
- **Empty State**: Message "Your todo list is currently empty."

### `complete <id>`
- **Input**: Integer ID.
- **Output**: Confirmation that task was completed.
- **Error**: "ID <id> not found" or "ID must be a number".

### `delete <id>`
- **Input**: Integer ID.
- **Output**: Confirmation that task was deleted.
- **Error**: "ID <id> not found" or "ID must be a number".
