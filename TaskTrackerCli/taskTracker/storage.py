import json
from json import JSONDecodeError

def read_task():
    try:
        with open("todos.json", "r") as f:
            todos = json.load(f)
    except FileNotFoundError:
        todos = []
    except JSONDecodeError:
        todos = []
    return todos


def write_task(todos):
    with open("todos.json", "w") as file:
        json.dump(todos, file, indent=4)
