import argparse
from rich import print
from models import User, Project, Task
from storage import load_data, save_data

users = load_data()


def find_user(username):
    for u in users:
        if u.username == username:
            return u
    return None


parser = argparse.ArgumentParser(description="Project Tracker CLI")
subparsers = parser.add_subparsers(dest="command")

# add user
add_user = subparsers.add_parser("add-user")
add_user.add_argument("username")

# list users
subparsers.add_parser("list-users")

# add project
add_project = subparsers.add_parser("add-project")
add_project.add_argument("username")
add_project.add_argument("project")

# list projects
list_projects = subparsers.add_parser("list-projects")
list_projects.add_argument("username")

# add task
add_task = subparsers.add_parser("add-task")
add_task.add_argument("username")
add_task.add_argument("project")
add_task.add_argument("task")

# complete task
complete_task = subparsers.add_parser("complete-task")
complete_task.add_argument("username")
complete_task.add_argument("project")
complete_task.add_argument("task")

args = parser.parse_args()

if args.command == "add-user":
    users.append(User(args.username))
    save_data(users)
    print("[green]User added[/green]")

elif args.command == "list-users":
    for u in users:
        print(f"- {u.username}")

elif args.command == "add-project":
    user = find_user(args.username)
    if user:
        user.add_project(Project(args.project))
        save_data(users)
        print("[green]Project added[/green]")
    else:
        print("[red]User not found[/red]")

elif args.command == "list-projects":
    user = find_user(args.username)
    if user:
        for p in user.projects:
            print(f"- {p.name}")
    else:
        print("[red]User not found[/red]")

elif args.command == "add-task":
    user = find_user(args.username)
    if user:
        for p in user.projects:
            if p.name == args.project:
                p.add_task(Task(args.task))
                save_data(users)
                print("[green]Task added[/green]")
                break
    else:
        print("[red]User not found[/red]")

elif args.command == "complete-task":
    user = find_user(args.username)
    if user:
        for p in user.projects:
            if p.name == args.project:
                for t in p.tasks:
                    if t.title == args.task:
                        t.completed = True
                        save_data(users)
                        print("[green]Task completed[/green]")
                        break