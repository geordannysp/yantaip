#! /usr/bin/python3

from pathlib import Path
import sys
import argparse
import json
import uuid
import os
from pprint import pprint

# TODO:
#  I should add more erorr prevention stuft

TASKSFILE = "tasks.json"
parser = argparse.ArgumentParser()


group = parser.add_mutually_exclusive_group(required=True)

group.add_argument("-a", "--add",    help="add a task")
group.add_argument("-u", "--update", help="update a task")
group.add_argument("-r", "--remove", help="delete a task")

group.add_argument("-s", "--show",   action="store_true",   help="delete a task")

parser.add_argument("-v", "--value", help="value to be updated in a task")
parser.add_argument("-d", "--description", help="add a description for a task")
parser.add_argument("-i", "--id", help="if of a tasks")

args = parser.parse_args()

def main():

    if args.add:
        if args.description:
            add(args.add, args.description)
        else:
            print(f"You should provided a description for the task")

    elif args.update:
        if args.id and args.value:
            update(args.id, args.update, args.value)
        else:
            print("not enough arguments")
            print("Use:")
            print("./main.py -u <title/description> -i <task id> -v <updated value>")

    elif args.remove:
            remove(args.remove)
    elif args.show:
        show()

def add(title, description):
    tasks = get_json_tasks()

    tasks[str(uuid.uuid4())] = {"title" : title, "description": description}

    update_task_file(TASKSFILE, tasks)

    print("task added")
    print(f"Title: {title}")
    print(f"Description: {description}")

def show():
    pprint(get_json_tasks())

def update(id, action, value):
    tasks = get_json_tasks()

    if action == "title":
        tasks[id]['title'] = value
        with open("tasks.json", "w") as f:
            json.dump(tasks, f, indent=2)
    elif action == "description":
        tasks[id]['description'] = value
        with open("tasks.json", "w") as f:
            json.dump(tasks, f, indent=2)

def remove(id):
    tasks = get_json_tasks()
    if tasks.pop(id, None):
        update_task_file(TASKSFILE, tasks)
    else:
        print(f"The {id} is not related to a task")

def get_json_tasks():
    if Path("tasks.json").exists():
        with open("tasks.json", "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        with open("tasks.json", "w") as f:
            f.write("{\n}\n")


def update_task_file(filenmae, json_string):
    with open(filenmae, "w") as f:
        json.dump(json_string, f, indent=2)
    if Path(filenmae).stat().st_size == 0:
        f.write("{\n}\n")


if __name__ == "__main__":
    main()
