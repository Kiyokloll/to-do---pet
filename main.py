from operator import index
from random import randint
from time import time

#list of tasks
tasks = []

def menu():
    print("Menu:")
    print("1. Add a task")
    print("2. View tasks")
    print("3. delete task")
    print("4. Mark task as completed")
    print("5. Exit")

#adding tasks
def add_task():
    task = input("Enter a task: ")
    tasks.append({"task": task, "completed": False})
    print(f"task '{task}' added.")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "completed" if task["completed"] else "not completed"
        print(f"{index}. {task['task']} - {status}")

def mark_done():
    view_tasks()
    if not tasks:
        return
    index = int(input("Enter the task number to mark as completed: ")) - 1
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print(f"task '{tasks[index]['task']}' marked as completed.")
    else:
        print("Invalid task number.")

def del_task():
    view_tasks()
    if not tasks:
        return
    index = int(input("Enter the task number to delete: ")) - 1
    if 0 <= index < len(tasks):
        removed_task = tasks.pop(index)
        print(f"task '{removed_task['task']}' deleted.")
    else:
        print("Invalid task number.")

#pet

pet = ["૮ • ﻌ - ა"]


class Pet(object):
    hunger_max = 10
    hunger_warning = 4
    hunger_reduce = 2

    def __init__(self, name):
        self.name = name
        self.hunger = randint(1, self.hunger_max)

    @property
    def mood(self):
        if self.hunger <= self.hunger_warning:
            return "hungry"
        return "full"

    def __str__(self):
        return f"{self.name} is {self.mood}."

    def feed(self):
        for index, task in enumerate(tasks):
            if task["completed"]:
                self.hunger = min(self.hunger + self.hunger_reduce, self.hunger_max)
                print(f"{self.name} has been fed. Hunger is now {self.hunger}.")
                return
            if Pet.mood == "hungry":
                print(f"{self.name} is hungry. Complete a task to feed it.")
                return
            if task["completed"] == False in time(36000):
                self.hunger = self.hunger - self.hunger_reduce
                return


while True: