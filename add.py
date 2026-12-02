import task_store


def add_task():
    name = input("Enter task name: ")

    if not name.strip():
        print("Task name cannot be empty!")
        return

    task = {
        "id": task_store.next_id,
        "name": name.strip(),
        "status": "Pending"
    }

    task_store.tasks.append(task)
    print("Task added successfully!")
    print("Task ID:", task_store.next_id)

    task_store.next_id += 1