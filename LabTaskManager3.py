"""
Tise Thomas
Lab: Task Manager Part 3
4-15-24
COP1000-4
"""

def add_task(tasks):
    task_name = input("Enter task name: ")
    task_description = input("Enter task description: ")
    task_due_date = input("Enter task due date: ")
    task = (task_name, task_description, task_due_date)
    tasks.append(task)
    print("Task added successfully.")

def view_tasks(tasks):
    if tasks:
        print("Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. Name: {task[0]}, Description: {task[1]}, Due Date: {task[2]}")
    else:
        print("No tasks.")

def remove_tasks(tasks):
    view_tasks(tasks)
    if tasks:
        index = int(input("Enter the task number to remove: ")) - 1
        if 0 <= index < len(tasks):
            removed_task = tasks.pop(index)
            print(f"Removed task: {removed_task}")
        else:
            print("Invalid task number.")
    else:
        print("No tasks to remove.")

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(','.join(task) + "\n")
    print("Tasks saved successfully.")

def load_tasks(tasks):
    tasks.clear()
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(tuple(line.strip().split(',')))
        print("Tasks loaded successfully.")
    except FileNotFoundError:
        print("No saved tasks found.")

def quit_program():
    print("Quitting program...")
    exit()

tasks = []

while True:
    print("\nTask Manager Menu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Save Tasks")
    print("5. Load Tasks")
    print("6. Quit")

    choice = input("Enter your choice: ")

    if choice == '1':
        print ("you chose to add tasks")
        add_task(tasks)
    elif choice == '2':
        print ("you chose view tasks")
        view_tasks(tasks)
    elif choice == '3':
        print("you chose to remove tasks")
        remove_tasks(tasks)
    elif choice == '4':
        print ("you chose to save tasks")
        save_tasks(tasks)
    elif choice == '5':
        print("you chose to load tasks")
        load_tasks(tasks)
    elif choice == '6':
        print("goodbye!")
        quit_program()
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
