from models.task import Task
from models.user import User

class Task_manager:
    def __init__(self):
        self.tasks = {}
        self.users = {}

    def create_task(self, title, description,due_date):
        task = Task(title, description,due_date)
        self.tasks[task.task_id] = task
        return task

    def delete_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Invalid Task{task_id}")

    def get_task(self, task_id):
        if task_id in self.tasks:
            task= self.tasks[task_id]
            task.display_info()
        else:
            print(f"invaild")

    def list_all_tasks(self):
        for task in self.tasks.values():
            task.display_info()


    def list_task_by_user(self, user_id):
        if user_id in self.users:
            user = self.users[user_id]
            for task in user.task_list:
                    task.display_info()
        else:
            print(f"User  not found.")


    def list_tasks_by_status(self, status):
        for task in self.tasks.values():
            if task.status == status:
                task.display_info()
            else:
                print(f"No tasks found with status '{status}'.")

    def create_users(self, name, email):
        user = User(name, email)
        self.users[user.user_id] = user
        return user

    def assign_task_to_user(self, task_id, user_id):
        if user_id in self.users and task_id in self.tasks:
            user = self.users[user_id]
            task = self.tasks[task_id]
            task.assign_to(user)