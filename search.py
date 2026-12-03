
import task_store


def search_task(task_id):

    for task in task_store.tasks:
        if task["id"] == task_id:
            return task

    return None


def complete_task(task_id):

    task = search_task(task_id)

    if task:
        task["status"] = "Completed"
        task_store.tasks.remove(task)
        task_store.completed_tasks.append(task)
        return True

    return False
