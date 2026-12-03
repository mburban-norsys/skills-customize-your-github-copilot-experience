import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", encoding="utf-8") as file:
        # TODO: Read and return the tasks from the JSON file.
        pass


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        # TODO: Write the tasks to the JSON file in an indented format.
        pass


def display_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    # TODO: Display each task's ID, title, and completion status.


def add_task(tasks, title):
    # TODO: Create a task with a unique ID, add it to tasks, and save the list.
    pass


def complete_task(tasks, task_id):
    # TODO: Find the task by ID, mark it complete, save the list, and report success.
    # Return False and show a message if the ID does not exist.
    pass


def main():
    tasks = load_tasks()

    while True:
        print("\nTask Tracker")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Mark a task complete")
        print("4. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            title = input("Task title: ").strip()
            if title:
                add_task(tasks, title)
            else:
                print("Task title cannot be empty.")
        elif choice == "2":
            display_tasks(tasks)
        elif choice == "3":
            try:
                task_id = int(input("Task ID: "))
                complete_task(tasks, task_id)
            except ValueError:
                print("Please enter a valid integer ID.")
        elif choice == "4":
            break
        else:
            print("Choose an option from 1 to 4.")


if __name__ == "__main__":
    main()