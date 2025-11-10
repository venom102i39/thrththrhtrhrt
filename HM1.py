class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.completed = False


class TaskManager:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def show_tasks(self):
        if not self.tasks:
            print(f"У {self.name} поки немає завдань ")
        else:
            print(f"Завдання користувача {self.name}:")
            for task in self.tasks:
                status = " виконано" if task.completed else " не виконано"
                print(f"- {task.title} (до {task.deadline}) — {status}")

    def mark_done(self, task_title):
        for task in self.tasks:
            if task.title == task_title:
                task.completed = True
                print(f"Завдання '{task_title}' позначене як виконане ")
                return
        print(f"Завдання '{task_title}' не знайдено ")


task1 = Task("Домашнє завдання", "Зробити вправи з інформатики", "12.11.2025")
task2 = Task("Повторити Python", "Пройти тему класи та об’єкти", "13.11.2025")

manager = TaskManager("Олег")

manager.add_task(task1)
manager.add_task(task2)

manager.show_tasks()

manager.mark_done("Домашнє завдання")

manager.show_tasks()
