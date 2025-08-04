from task import Task
from storage import load_from_json, save_to_json
from datetime import datetime

def view_tasks_menu(tasks):
    print("1. normal view")
    print("2. sorted by priority")
    print("3. choose a filter (category)")
    while True:
        choice = int(input("> "))
        if 1 <= choice <= 3:
            break
        else:
            print("Invalid option!")
    if choice == 1:
        view_tasks(tasks)
    elif choice == 2:
        view_sorted_tasks(tasks)
    else:
        view_filtered_tasks(tasks)

def view_sorted_tasks(tasks):
    if not tasks:
        print("No tasks yet")
    else:
        sorted_tasks = sorted(tasks, key=lambda x:x.priority)
        view_tasks(sorted_tasks)

def view_filtered_tasks(tasks):
    categories = extract_categories(tasks)
    print("Choose a category: ")
    for i, cat in enumerate(categories, start=1):
        print(f"{i}. {cat}")
    while True:
        choice = int(input("> "))
        if 1 <= choice <= len(categories):
            break
        else:
            print("Invalid option!")
    view_tasks(tasks, categories[choice-1])

def extract_categories(tasks):
    cat = [tasks[0].category]
    for task in tasks[1:]:
        if not(task.category in cat):
            cat.append(task.category)
    return cat

def view_tasks(tasks, cat="all"):
    if not tasks:
        print("No tasks yet")
    else:
        i = 1
        for task in tasks:
            status = '✔' if task.done else '✗'
            if cat == "all" or task.category == cat:
                print(f"{i}- {status} {task.title} (cat: {task.category} - priority: {task.priority}) - due for {task.due_date}")
                i += 1
        if i == 1 and cat != "all":
            print("No tasks in this category!")
        

def add_task(tasks, filename):
    print("*** Adding a task ***")
    title = input("Title: ")
    category = input("Category: ")
    print("Priority: 1(HIGH), 2(MED), 3(LOW)")
    while True:
        p = int(input("> "))
        if not(1<= p <= 3):
            print("Invalid option!")
        else:
            break

    print("Due date: ")
    print("Please follow the following format: (DD/MM/YYYY) the year is optional")
    while True:
        date = input("> ")
        if validate_date(parse_date(date)):
            break
        else:
            print("Invalid format!")
    task = Task(title, category, p, date)
    tasks.append(task)
    save_to_json(filename, tasks)

def parse_date(date):
    try:
        if date.count('/') == 2:
            return datetime.strptime(date, "%d/%m/%Y")
        elif date.count('/') == 1:
            temp_date = datetime.strptime(date, "%d/%m")
            year = datetime.now().year
            try:
                return temp_date.replace(year=year)
            except ValueError:
                return None
        else:
            return None
    except ValueError:
        return None
        

def validate_date(date):
    try:
        if date.count('/') == 2:
            datetime.strptime(date, "%d/%m/%Y")
        elif date.count('/') == 1:
            datetime.strptime(date, "%d/%m")
        else:
            return False
        return True
    except ValueError:
        return False

def mark_done(tasks, filename):
    print("Enter the task's number: ")
    while True:
        num = int(input("> "))
        if (num > len(tasks)):
            print("Invalid option!")
        else:
            break
    tasks[num-1].mark_done()
    save_to_json(filename, tasks)

def mark_not_done(tasks, filename):
    print("Enter the task's number: ")
    while True:
        num = int(input("> "))
        if (num > len(tasks)):
            print("Invalid option!")
        else:
            break
    tasks[num-1].mark_undone()
    save_to_json(filename, tasks)

def delete_task(tasks, filename):
    print("Enter the task's number: ")
    while True:
        num = int(input("> "))
        if (num > len(tasks)):
            print("Invalid option!")
        else:
            break
    tasks.pop(num-1)
    save_to_json(filename, tasks)

filename = "tasks.json"
tasks = load_from_json(filename)

while True:
    print("=== TO-DO APP ===")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Mark task as done")
    print("4. Mark task as not done")
    print("5. Delete a task")
    print("6. Exit")
    choice = int(input("> Enter your choice: "))
    if choice == 1:
        view_tasks_menu(tasks)
    elif choice == 2:
        add_task(tasks, filename)
    elif choice == 3:
        mark_done(tasks, filename)
    elif choice == 4:
        mark_not_done(tasks, filename)
    elif choice == 5:
        delete_task(tasks, filename)
    elif choice == 6:
        break
    else:
        print("Invalid option!")