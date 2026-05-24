from task import Task
from task_queue import TaskQueue

def main():
    queue = TaskQueue()
    queue.add(Task(1, "new", 5))
    queue.add(Task(2, "done", 3))
    queue.add(Task(3, "new", 9))
    queue.add(Task(4, "in_progress", 7))

    print("=== 1. Базовая итерация ===")
    for task in queue:
        print(task)

    print("\n=== 2. Повторный обход ===")
    count = sum(1 for _ in queue)
    print(f"Всего задач: {count}")

    print("\n=== 3. Ленивая фильтрация по статусу ===")
    new_tasks = queue.filter_by_status("new")
    print(f"Тип объекта: {type(new_tasks)}")
    for task in new_tasks:
        print(task)

    print("\n=== 4. Фильтрация по приоритету в список ===")
    high_prio = list(queue.filter_by_priority(7))
    print(high_prio)

if __name__ == "__main__":
    main()