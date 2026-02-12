import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Display tasks
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.\n")
        return
    
    print("\nYour Tasks:\n")
    for i, task in enumerate(tasks, 1):
        status = "✔ Completed" if task["done"] else "❌ Pending"
        print(f"{i}. {task['title']} - {status}")
    print()

# Add new task
def add_task(tasks):
    title = input("Enter task title: ")
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print("Task added successfully!\n")

# Mark task as complete
def complete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to mark complete: "))
        tasks[task_no - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as completed!\n")
    except (ValueError, IndexError):
        print("Invalid task number!\n")

# Delete task
def delete_task(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to delete: "))
        removed = tasks.pop(task_no - 1)
        save_tasks(tasks)
        print(f"Task '{removed['title']}' deleted successfully!\n")
    except (ValueError, IndexError):
        print("Invalid task number!\n")

# Main Menu
def main():
    tasks = load_tasks()

    while True:
        print("==== SMART TO-DO MANAGER ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Complete")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
    