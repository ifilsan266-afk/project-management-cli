import json
from models import User, Project, Task

DATA_FILE = "data.json"


def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            raw = json.load(f)
    except FileNotFoundError:
        return []

    users = []
    for u in raw:
        user = User(u["username"])
        for p in u["projects"]:
            project = Project(p["name"])
            for t in p["tasks"]:
                task = Task(t["title"], t["completed"])
                project.add_task(task)
            user.add_project(project)
        users.append(user)
    return users


def save_data(users):
    with open(DATA_FILE, "w") as f:
        json.dump([u.to_dict() for u in users], f, indent=4)