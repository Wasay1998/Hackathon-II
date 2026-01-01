# Data Model: Todo CLI Core

## Entities

### TodoTask
Represents a single task in the system.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| id | int | Unique auto-incrementing identifier | Must be >= 1 |
| description | str | Content of the task | Non-empty, max 500 chars |
| status | str | Status of the task | Must be 'Pending' or 'Completed' |

## Relationships
- The system manages a flat collection of `TodoTask` entities in an in-memory list.

## State Transitions

| Initial State | Action | Final State |
|---------------|--------|-------------|
| None | Add | Pending |
| Pending | Complete | Completed |
| Completed | Complete | Completed (No change) |
| Any | Delete | Removed from memory |
