from datetime import datetime


class Task:
    t_id = 10

    def __init__(self, title, description,due_date, status="To Do", priority="Medium"):
        Task.t_id += 1
        self.task_id = Task.t_id
        self.title = title
        self.description = description
        self.date=datetime.strptime (due_date,"%Y-%m-%d")
        self.assigned_to = None
        self.status = status
        self.priority = priority
        

    def update_status(self, new_status):
        status = ["In Progress", "Done", "To do"]
        if new_status in status:
            self.status = new_status
        else:
            print("Invalid status")

    def update_priority(self, new_priority):
        priority = ["Low", "Medium", "High"]
        if new_priority in priority:
            self.priority = new_priority
        

    def assign_to(self, user):
        self.assigned_to = user.name
        user.task_list.append(self)

    def __str__(self):
        return f"{self.task_id}: {self.title} (Priority: {self.priority}, Status: {self.status})"

    def display_info(self):
        print(f"\nTask ID   : {self.task_id}")
        print(f"Title       : {self.title}")
        print(f"Description : {self.description}")
        print(f"Status      : {self.status}")
        print(f"Priority    : {self.priority}")
        print(f"Assigned to : {self.assigned_to}")
        print(f"Due Date    : {self.date}")

