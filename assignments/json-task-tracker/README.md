# 📘 Assignment: Persistent Task Tracker with JSON

## 🎯 Objective

In a team, build a command-line task tracker that saves tasks in a JSON file and restores them when the program starts again. Practice working with lists and dictionaries, reading and writing files, and organizing a small Python program.

## 📝 Tasks

### 🛠️ Load and Save Tasks

#### Description
Complete the storage functions in the starter code. The program should load tasks from `tasks.json` when the file exists and begin with an empty task list when it does not.

#### Requirements
Completed program should:

- Use Python's built-in `json` module to read and write `tasks.json`
- Store tasks as a JSON list of objects with an integer `id`, a `title`, and a `completed` value
- Return an empty list when `tasks.json` does not exist yet
- Save the task list in a readable, indented format


### 🛠️ Add and Display Tasks

#### Description
Implement the options for adding a task and displaying the current task list in the command-line menu.

#### Requirements
Completed program should:

- Prompt the user for a task title and assign the task a unique integer ID
- Set each new task's `completed` value to `false`
- Display every task's ID, title, and completion status
- Save new tasks so they are still available after restarting the program


### 🛠️ Mark Tasks Complete and Test Persistence

#### Description
Add the option to mark a task complete by entering its ID, then verify the saved data survives a restart.

#### Requirements
Completed program should:

- Find a task by ID and change its `completed` value to `true`
- Save the updated list to `tasks.json`
- Give a clear message when the entered ID does not match a task
- Demonstrate that added tasks and completion changes remain after closing and reopening the program