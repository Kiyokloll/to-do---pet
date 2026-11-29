tasks = []

def menu():
    print("Menu:")
    print("1. Add a task")
    print("2. View tasks")
    print("3. delete task")
    print("4. Mark task as completed")
    print("5. Exit")

def add_task():
    task = input("Enter a task: ")
    tasks.append({"task": task, "completed": False})
    print(f"task '{task}' added.")

def view_tasks():
