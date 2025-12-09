class User:
    id = 0

    def __init__(self, name, email):
        User.id += 1
        self.user_id = User.id
        self.name = name
        self.email = email
        self.task_list = []

    def add_task(self, task):
        self.task_list.append(task)

    def remove_task(self, task_id):
        for task in self.task_list:
            if task.task_id == task_id:
                self.task_list.remove(task)
                print(f"{task_id} is removed from user")
            else:
                print(f"{task_id} doesnot found in user")

    def view_task_status(self,status):
        for task in self.task_list:
            if task.status==status:
                task.display_info()
            else:
                print(f"no task found from this {status}")