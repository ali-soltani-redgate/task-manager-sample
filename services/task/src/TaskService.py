



from services.task.src.Task import Task


class TaskService:
    def __init__(self):
        pass

    def create_task(self, title, description):
        task = Task(title=title, description=description)
        return task

    def get_task(self, task_id):
        raise NotImplementedError

    def update_task(self, task):
        raise NotImplementedError

    def delete_task(self, task_id):
        raise NotImplementedError

    def list_tasks(self):
        raise NotImplementedError
