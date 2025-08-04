import json
import os
from task import Task

def save_to_json(filename, tasks):
    data = []
    for task in tasks:
        data.append(task.to_dict())
    
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

def load_from_json(filename):
    try:
        if not os.path.exists(filename):
            print(f"{filename} not found!")
            return []
        with open(filename, 'r') as file:
            data = json.load(file)
        tasks = []
        for element in data:
            tasks.append(Task.from_dict(element))
        return tasks
    except json.JSONDecodeError as e:
        print(f"Error handling file: {e}")
        return []
    except IOError as e:
        print(f"Error reading file: {e}")
        return []

    