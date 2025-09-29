from pathlib import Path

# Project root (folder where main.py is located)
PROJECT_ROOT = Path(__file__).resolve().parent
DATA_FOLDER = PROJECT_ROOT / "data"
DATA_FOLDER.mkdir(exist_ok=True)

# Configurable file path
TODO_FILE = DATA_FOLDER / "todo_list.txt"


def load_tasks():
    """Load tasks from the file, return as a list of dicts."""
    if not TODO_FILE.exists():
        return []
    lines = TODO_FILE.read_text().splitlines()
    tasks = []
    for line in lines:
        if line.strip():
            text, status = line.rsplit("||", 1)
            tasks.append({"task": text, "done": status == "done"})
    return tasks


def save_tasks(tasks):
    """Save tasks list of dicts to the file."""
    with open(TODO_FILE, "w") as f:
        for t in tasks:
            status = "done" if t["done"] else "pending"
            f.write(f"{t['task']}||{status}\n")


def add_task(task):
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)


def edit_task(index, new_task):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["task"] = new_task
        save_tasks(tasks)


def complete_task(indices):
    tasks = load_tasks()
    for i in sorted(indices, reverse=True):
        if 0 <= i < len(tasks):
            tasks[i]["done"] = True
    save_tasks(tasks)


def delete_task(indices):
    """Remove tasks permanently (if needed later)."""
    tasks = load_tasks()
    tasks = [t for i, t in enumerate(tasks) if i not in indices]
    save_tasks(tasks)


def show_tasks():
    """Return current tasks list."""
    return load_tasks()
