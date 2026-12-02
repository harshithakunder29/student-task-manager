import task_store


def delete_task(task_id):

    for task in task_store.tasks:
        if task["id"] == task_id:
            task_store.tasks.remove(task)
            return True

    return False