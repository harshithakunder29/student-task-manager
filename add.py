
import task_store


def add_task(name, description=""):

    if not name or not name.strip():
        return False

    task = {
        "id": task_store.next_id,
        "name": name.strip(),
        "description": description.strip(),
        "status": "Pending"
    }

    task_store.tasks.append(task)
    task_store.next_id += 1

    return True
