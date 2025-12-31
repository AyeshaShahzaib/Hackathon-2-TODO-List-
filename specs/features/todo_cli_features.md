# Todo CLI Application: Detailed Feature Specification

This document provides a detailed specification for the features of the Todo CLI application, as outlined in the `todo_cli_constitution.md`. It serves as the blueprint for implementation.

## 1. Task Data Model

A single Todo item shall be represented by the following data structure. This model will be held in-memory.

- **`id`**:
  - **Type:** Integer
  - **Description:** A unique, positive integer identifying the task.
  - **Rules:** Must be unique and auto-incrementing, starting from 1. It is the primary key for identifying a task.

- **`description`**:
  - **Type:** String
  - **Description:** The text content of the task.
  - **Rules:** Cannot be an empty or whitespace-only string.

- **`status`**:
  - **Type:** String (Enum)
  - **Description:** The current state of the task.
  - **Rules:** Must be one of two values: `incomplete` or `complete`. The default value upon task creation is `incomplete`.

## 2. Core Features

### 2.1. Add Task

- **User Story:** As a user, I want to add a new task to my todo list so that I can remember what I need to do.
- **Acceptance Criteria:**
  - GIVEN I invoke the `add` command with a valid task description.
  - WHEN the command is executed.
  - THEN a new task is created in the in-memory list.
  - AND the new task is assigned a unique, auto-incremented ID.
  - AND the new task has the provided description.
  - AND the new task has a default status of `incomplete`.
  - AND a confirmation message is displayed to the user, like: `Successfully added task: "Buy milk" (ID: 1)`.
- **CLI Command Example:**
  ```sh
  todo add "Schedule dentist appointment"
  ```
- **Error Handling:**
  - If no description is provided or the description is empty, the system SHALL display an error: `Error: Task description cannot be empty.`

### 2.2. View Tasks

- **User Story:** As a user, I want to see all my tasks so that I know what is on my to-do list and what their statuses are.
- **Acceptance Criteria:**
  - GIVEN I have one or more tasks in my list.
  - WHEN I invoke the `view` command.
  - THEN all tasks are displayed in a formatted list, sorted by ID in ascending order.
  - AND each task in the list displays its ID, status, and description.
  - AND the status is visually distinct (e.g., `[ ]` for incomplete, `[X]` for complete).
  - GIVEN the task list is empty.
  - WHEN I invoke the `view` command.
  - THEN a message is displayed: `No tasks to show.`
- **CLI Command Example:**
  ```sh
  todo view
  ```
- **Example Output:**
  ```
  ID | Status  | Description
  -----------------------------------------
  1  | [ ]     | Schedule dentist appointment
  2  | [X]     | Buy milk
  ```

### 2.3. Update Task

- **User Story:** As a user, I want to change the description of an existing task so that I can correct mistakes or add details.
- **Acceptance Criteria:**
  - GIVEN an existing task identified by its ID.
  - WHEN I invoke the `update` command with that ID and a new, valid description.
  - THEN the description of the specified task is updated in memory.
  - AND a confirmation message is displayed: `Successfully updated task <id>.`
- **CLI Command Example:**
  ```sh
  todo update 1 "Schedule yearly dentist appointment"
  ```
- **Error Handling:**
  - If the provided ID does not correspond to an existing task, the system SHALL display an error: `Error: Task with ID <id> not found.`
  - If the new description is empty or invalid, the system SHALL display an error: `Error: Task description cannot be empty.`
  - If the ID is not a valid integer, the system SHALL display an error: `Error: Invalid ID format. Please provide a number.`

### 2.4. Delete Task

- **User Story:** As a user, I want to remove a task from my list when it is no longer needed.
- **Acceptance Criteria:**
  - GIVEN an existing task identified by its ID.
  - WHEN I invoke the `delete` command with that ID.
  - THEN the specified task is permanently removed from the in-memory list.
  - AND a confirmation message is displayed: `Successfully deleted task <id>.`
- **CLI Command Example:**
  ```sh
  todo delete 2
  ```
- **Error Handling:**
  - If the provided ID does not correspond to an existing task, the system SHALL display an error: `Error: Task with ID <id> not found.`
  - If the ID is not a valid integer, the system SHALL display an error: `Error: Invalid ID format. Please provide a number.`

### 2.5. Mark Task Complete

- **User Story:** As a user, I want to mark a task as complete so that I can track my progress.
- **Acceptance Criteria:**
  - GIVEN an existing task with a status of `incomplete`.
  - WHEN I invoke the `complete` command with the task's ID.
  - THEN the status of the specified task is changed to `complete`.
  - AND a confirmation message is displayed: `Marked task <id> as complete.`
- **CLI Command Example:**
  ```sh
  todo complete 1
  ```
- **Error Handling:**
  - If the provided ID does not correspond to an existing task, the system SHALL display an error: `Error: Task with ID <id> not found.`
  - If the task is already `complete`, the system SHALL display an informational message: `Task <id> is already marked as complete.`
  - If the ID is not a valid integer, the system SHALL display an error: `Error: Invalid ID format. Please provide a number.`
