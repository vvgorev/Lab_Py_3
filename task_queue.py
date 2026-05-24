from task import Task

class TaskQueue:
    def __init__(self):
        self._tasks = []

    def add(self, task: Task):
        self._tasks.append(task)

    def __iter__(self):
        for task in self._tasks:
            yield task

    def filter_by_status(self, status: str):
        for task in self:
            if task.status == status:
                yield task

    def filter_by_priority(self, min_priority: int):
        for task in self:
            if task.priority >= min_priority:
                yield task