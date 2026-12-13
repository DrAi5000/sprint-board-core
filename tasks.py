def add_task(tasks: list, title: str, priority: str = "medium") -> list:
    tasks.append({"title": title, "priority": priority, "done": False})
    return tasks

def complete_task(tasks: list, title: str) -> bool:
    for task in tasks:
        if task["title"] == title:
            task["done"] = True
            return True
    return False
