import json
import os

FILE_NAME = "tasks.json"

#Load tasks from JSON file

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

#Save tasks to JSON file

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

#Save tasks to JSON file

def save_tasks():
 with open(FILE_NAME, "w") as file:
  json.dump(tasks, file, indent=4)

tasks = load_tasks()

#Add Task

def add_task():
 name = input("Enter Task Name: ")
 description = input("Enter Task Description: ")

task = {
    "id": max([t["id"] for t in tasks], default=0) + 1,
    "name": "name",
    "description": "description",
    "status": "Pending"
}

tasks.append(task)
save_tasks()

print("Task Added Successfully!")

#View Tasks

def view_tasks():
 if not tasks:
  print("No Tasks Available!")
 return

for task in tasks:
    print("\nTask ID:", task["id"])
    print("Name:", task["name"])
    print("Description:", task["description"])
    print("Status:", task["status"])

#Update Task

def update_task():
 task_id = int(input("Enter Task ID: "))

 for task in tasks:
    if task["id"] == task_id:
        task["name"] = input("Enter New Task Name: ")
        task["description"] = input("Enter New Description: ")

        save_tasks()
        print("Task Updated Successfully!")
    return

print("Task Not Found!")

#Delete Task

def delete_task():
 task_id = int(input("Enter Task ID: "))

 for task in tasks:
   if task["id"] == task_id:
        tasks.remove(task) 
        save_tasks()
        print("Task Deleted Successfully!")
   return

print("Task Not Found!")

#Update Task Status

def task_status():
 task_id = int(input("Enter Task ID: "))

 for task in tasks:
    if task["id"] == task_id:
        print("1. Pending")
        print("2. Completed")

        choice = input("Enter Status: ")

        if choice == "1":
            task["status"] = "Pending"
        elif choice == "2":
            task["status"] = "Completed"
        else:
            print("Invalid Choice!")
            return

        save_tasks()
        print("Status Updated Successfully!")
        return

print("Task Not Found!")

#Search Task

def search_task():
 name = input("Enter Task Name to Search: ").lower()

 for task in tasks:
    if name in task["name"].lower():
        print("\nTask Found!")
        print("ID:", task["id"])
        print("Name:", task["name"])
        print("Description:", task["description"])
        print("Status:", task["status"])
        return 

