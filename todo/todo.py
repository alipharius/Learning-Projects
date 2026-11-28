
import json
import os


class Task:
    def __init__(self, name, status=False):
        self.name = name
        self.status = status

    def to_dict(self):
        return {
            "name": self.name,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["status"])



tasks = []
FILE_NAME = "tasks.json"


def show_tasks():
    if not tasks:
        print("No tasks available.")
        return

    for i, task in enumerate(tasks):
        status = "Done" if task.status else "Pending"
        print(f"{i + 1}. {task.name} - {status}")


def get_task_index():
    if not tasks:
        print("No tasks available.")
        return None

    show_tasks()

    try:
        task_number = int(input("Enter task number: ")) - 1

        if 0 <= task_number < len(tasks):
            return task_number
        else:
            print("Invalid task number.")
            return None

    except ValueError:
        print("Please enter a valid number.")
        return None


def add_task():
    task_name = input("Enter the task name: ").strip()

    if not task_name:
        print("Task name cannot be empty.")
        return

    tasks.append(Task(task_name))
    print(f"Task '{task_name}' added.")


def mark_done():
    index = get_task_index()

    if index is None:
        return

    if tasks[index].status:
        print("This task is already completed.")
    else:
        tasks[index].status = True
        print(f"Task '{tasks[index].name}' marked as done.")


def mark_pending():
    index = get_task_index()

    if index is None:
        return

    if not tasks[index].status:
        print("This task is already pending.")
    else:
        tasks[index].status = False
        print(f"Task '{tasks[index].name}' marked as pending.")


def delete_task():
    index = get_task_index()

    if index is None:
        return

    deleted_task = tasks.pop(index)
    print(f"Task '{deleted_task.name}' deleted.")


def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(
            [task.to_dict() for task in tasks],
            file,
            indent=4
        )


def load_tasks():
    global tasks

    if not os.path.exists(FILE_NAME):
        tasks = []
        return

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        tasks = [Task.from_dict(item) for item in data]

    except (json.JSONDecodeError, KeyError, TypeError):
        print("Could not load tasks. Starting with an empty list.")
        tasks = []


def main():
    load_tasks()

    while True:
        print("\nTo-Do List Application")
        print("1. Add Task")
        print("2. Mark Task as Done")
        print("3. Show Tasks")
        print("4. Delete Task")
        print("5. Mark Task as Pending")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_task()
            save_tasks()

        elif choice == "2":
            mark_done()
            save_tasks()

        elif choice == "3":
            show_tasks()

        elif choice == "4":
            delete_task()
            save_tasks()

        elif choice == "5":
            mark_pending()
            save_tasks()

        elif choice == "6":
            save_tasks()
            print("Exiting the application.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
