import csv

FILE_NAME = "tasks.csv"
tasks = []

# Load tasks
def load_tasks():
    tasks.clear()
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append({
                    "task": row["task"],
                    "done": row["done"] == "True",
                    "priority": row["priority"],
                    "due": row["due"]
                })
    except FileNotFoundError:
        pass

# Save tasks
def save_tasks():
    with open(FILE_NAME, mode="w", newline="") as file:
        fieldnames = ["task", "done", "priority", "due"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(tasks)

# Show tasks
def show_tasks():
    if not tasks:
        print("No tasks available")
        return

    print("\nYour Tasks:")
    for i, t in enumerate(tasks):
        status = "✅" if t["done"] else "❌"
        print(f"{i+1}. {t['task']} [{status}] | Priority: {t['priority']} | Due: {t['due']}")

# Add task
def add_task():
    name = input("Enter task: ")
    priority = input("Enter priority (High/Medium/Low): ")
    due = input("Enter due date (YYYY-MM-DD): ")

    tasks.append({
        "task": name,
        "done": False,
        "priority": priority,
        "due": due
    })
    print("Task added")

# Delete task
def delete_task():
    show_tasks()
    try:
        index = int(input("Enter task number to delete: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print("Removed:", removed["task"])
        else:
            print("Invalid index")
    except ValueError:
        print("Enter valid number")

# Mark done
def mark_done():
    show_tasks()
    try:
        index = int(input("Enter task number to mark done: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
            print("Task completed ✅")
        else:
            print("Invalid index")
    except ValueError:
        print("Enter valid number")

# Main loop
load_tasks()

while True:
    print("\n1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Mark Done")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        mark_done()
    elif choice == "5":
        save_tasks()
        print("Saved. Exiting...")
        break
    else:
        print("Invalid choice")