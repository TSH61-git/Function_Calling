import datetime

# In-memory database - This list will reset every time the server restarts
tasks = []
task_id_counter = 1

def get_tasks(status=None, type=None, start_date=None):
    """
    Retrieves a list of tasks from the database with optional filtering.
    
    :param status: Filter tasks by their current status (e.g., 'Open', 'Done').
    :param type: Filter tasks by category (e.g., 'Work', 'Personal', 'Studies').
    :param start_date: Filter tasks by a specific start date (Format: YYYY-MM-DD).
    :return: A list of tasks matching the specified criteria.
    """
    filtered = tasks
    if status:
        filtered = [t for t in filtered if t['status'] == status]
    if type:
        filtered = [t for t in filtered if t['type'] == type]
    if start_date:
        filtered = [t for t in filtered if t['start_date'] == start_date]
    return filtered

def add_task(title, description, type, start_date=None, end_date=None, status="Open"):
    """
    Creates a new task and appends it to the task list.
    
    :param title: The title of the task.
    :param description: Detailed information about the task.
    :param type: The category/classification of the task.
    :param start_date: The date the task begins (Defaults to today's date).
    :param end_date: The expected completion date (Optional).
    :param status: The initial status of the task (Defaults to 'Open').
    :return: The newly created task dictionary including its unique ID.
    """
    global task_id_counter
    new_task = {
        "id": task_id_counter,
        "title": title,
        "description": description,
        "type": type,
        "start_date": start_date or str(datetime.date.today()),
        "end_date": end_date,
        "status": status
    }
    tasks.append(new_task)
    task_id_counter += 1
    return new_task

def update_task(task_id, **kwargs):
    """
    Updates specific fields of an existing task identified by its ID.
    
    :param task_id: The unique identifier of the task to be updated.
    :param kwargs: Dynamic fields to update (e.g., title="New Title", status="Done").
    :return: The updated task object or an error message if the task is not found.
    """
    for task in tasks:
        if task['id'] == int(task_id):
            # Only update fields that were provided and are not None
            task.update({k: v for k, v in kwargs.items() if v is not None})
            return task
    return {"error": "Task not found"}

def delete_task(task_id):
    """
    Removes a task from the database based on its unique ID.
    
    :param task_id: The unique identifier of the task to be deleted.
    :return: A confirmation message indicating the task was deleted.
    """
    global tasks
    tasks = [t for t in tasks if t['id'] != int(task_id)]
    return {"message": f"Task {task_id} deleted"}