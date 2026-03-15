"""
Tise Thomas
Lab: Task Manager Part 2
4-12-24
COP1000-4
"""

def add_tasks():
    print("Adding tasks...")

def view_tasks():
    print("Viewing tasks...")

def remove_tasks():
    print("Removing tasks...")

def save_tasks():
    print("Saving tasks...")

def load_tasks():
    print("Loading tasks...")

def quit_program():
    print("Quitting program...")
    exit()

while True:
    print("Task Manager Menu:")
    print("1. Add Tasks")
    print("2. View Tasks")
    print("3. Remove Tasks")
    print("4. Save Tasks")
    print("5. Load Tasks")
    print("6. Quit")

    choice = input("Enter your choice: ")

    if choice == '1':
        print ("you chose to add tasks")
        add_tasks()
    elif choice == '2':
        print ("you chose view tasks")
        view_tasks()
    elif choice == '3':
        print("you chose to remove tasks")
        remove_tasks()
    elif choice == '4':
        print ("you chose to save tasks")
        save_tasks()
    elif choice == '5':
        print("you chose to load tasks")
        load_tasks()
    elif choice == '6':
        print ("Goodbye!")
        quit_program()
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")

    if choice == '6':
        break
def add_task(task_name, task_description, task_due_date):
    tasks.append((task_name, task_description, task_due_date))

tasks = []
add_task("Task1", "Description1", "2023-12-31")
print("Task added successfully.")
def remove_task():
    task_name = input("Enter the name of the task to remove: ")
    for task in tasks:
        if task[0] == task_name:
            tasks.remove(task)
            print(f"Task '{task_name}' removed successfully.")
            return
    print(f"Task '{task_name}' not found.")
    
