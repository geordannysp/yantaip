#! /usr/bin/python3

from pathlib import Path
import sys
import argparse

#  TODO:
#  Handle the whole json file for adding, updating and deleting task.

parser = argparse.ArgumentParser()

parser.add_argument("-a","--add",    action="store_true", required=False,  description="", help="add a task")
parser.add_argument("-u","--update", action="store_true", required=False,  description="", help="update a task")
parser.add_argument("-d","--delete", action="store_true", required=False,  description="", help="delete a task")

args = parser.parse_args()

def main():
    if sum ((args.add, args.update, args.delete)) > 1:
        print("you can only perform one action")
        return

    print(args.filename)

    if args.add == 1:
        add()
    elif args.update == 1:
        update()
    else:
        delete()


def add():
    print("add")
    pass

def update():

    print("update")
    pass

def delete():
    print("delete")
    pass

def get_tasks():
    if Path("tasks.json").exists():
        with open("tasks.json", "r+") as f:
            return f.read()
    else:
        with open("tasks.json", "w") as f:
            f.write("{\n}\n")


if __name__ == "__main__":
    main()
