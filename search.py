import task_store


def search_task():
    try:
        task_id = int(input("Enter Task ID to search: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    for task in task_store.tasks:
        if task["id"] == task_id:
            print("Task Found!")
            print("Task ID:", task["id"])
            print("Task Name:", task["name"])
            print("Status:", task["status"])
            return

    print("Task not found!")


def complete_task():
    try:
        task_id = int(input("Enter Task ID to complete: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    for task in task_store.tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            print("Task marked as Completed!")
            return

    print("Task not found!")