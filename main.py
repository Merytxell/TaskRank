import csv
from datetime import datetime


def get_file_path():
    return"data/TaskRank.csv"

def load_tasks(file_path):
    tasks = []
    with open(file_path, "r", encoding="cp1252") as file:
        csv_reader = csv.DictReader(file)

        for row in csv_reader:
            tasks.append(row)

    return tasks

def sort_tasks(tasks):
    tasks.sort(key=lambda task:int(task["Score"]), reverse=True )

    return tasks

def get_top_3(tasks):
    top_3 = tasks[0:3]
    return top_3

def get_urgent_tasks(tasks):
    urgent_tasks=[]
    today=datetime.today()

    for task in tasks:
        deadline = task["échéance"]

        if deadline != "":
            deadline_date = datetime.strptime(deadline, "%d/%m/%y")
            difference = deadline_date- today
            difference = difference.days

            if difference <= 7:
                urgent_tasks.append(task)

    return urgent_tasks


file_path = get_file_path()
tasks=load_tasks(file_path)

tasks=sort_tasks(tasks)
top_3=get_top_3(tasks)

print("=== Top 3 des tâches ===")
for task in top_3:
    print(task["Tâches"], "-", task["Score"])

urgent_tasks = get_urgent_tasks(tasks)
urgent_tasks = sort_tasks(urgent_tasks)
top_3_urgent = get_top_3(urgent_tasks)

print("\n=== Top 3 des tâches urgentes ===")
for task in top_3_urgent:
    print(task["Tâches"], "-", task["Score"])

