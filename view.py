import task_store


def view_tasks():
    if not task_store.tasks:
        print("No tasks available!")
        return

    print("\n----- TASK LIST -----")

    for task in task_store.tasks:
        print("Task ID:", task["id"])
        print("Task Name:", task["name"])
        print("Status:", task["status"])
        print("--------------------")