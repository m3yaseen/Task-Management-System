
from manager.task_manager import Task_manager

def main():
    a = Task_manager()
    print("\n\t----TASK MANAGEMENT SYSTEM----")

    while True:
        print("\n-Choices-")
        print("1.Create Users")
        print("2.Create Tasks")
        print("3.List All Tasks")    
        print("4.Assign Task to User")
        print("5.Update Task Status")
        print("6.Update Task Priority")
        print("7.List Tasks by User")
        print("8.List Tasks by Status")
        print("9.List Task by Task ID")
        print("10.Delete Task")
        print("11.Break")


        try:
            x=int(input("Enter your choice (1-11): "))
        except ValueError:
            print("Enter a number")
            continue

        if x==1:
            try:
                n1=int(input("\nHow many users you want to add : "))
                for i in range(n1):
                    print(f"\nEnter the detail of user{i+1}")

                    while True:
                        try:
                            name=input("Enter user name = ").strip()
                            if not name:
                                raise ValueError("WARNING!,name cannot be empty")
                            if not name.replace(" "," ").isalpha():
                                raise ValueError("WARNING!,Name must contain only letters")
                            break
                        except ValueError as q:
                            print("WARNING",q)

                    while True: 
                        try:
                            email=input("Enter user email = ").strip()
                            if not email:
                                raise ValueError("WARNING!,email cannot be empty")                        
                            break
                        except ValueError as q:
                            print("WARNING!",q)
               
                    a.create_users(name,email)
                    print(f"User{i+1} created successfully")
                    
            except ValueError:
                print("WARNING!,Invalid USER")
                   
                

        elif x==2:
            try:
                n2=int(input("\nhow many tasks you want to add : "))
                for j in range(n2):
                    print(f"\nEnter the task{j+1}")

                    while True:
                        try:
                            title=input("Enter your task title = ").strip()
                            if not title:
                                raise ValueError("WARNING!,Title Cannot be Empty")
                            break
                        except ValueError as q:
                             print("WARNING!",q)

                    while True:
                        try:
                            description=input("Enter your task Description = ").strip()
                            if not description:
                                raise ValueError("WARNING!,Desription Cannot be Empty")
                            break
                        except ValueError as q:
                            print("WARNING!",q)

                    from datetime import datetime        
                    while True:
                        try:
                            date=input("Enter last date YYYY-MM-DD = ").strip()
                            datetime.strptime(date, "%Y-%m-%d")
                            break
                        except ValueError:
                            print("WARNING!,Invalid date format")
                    a.create_task(title,description,date)
                    print(f"Task{j+1} created successfully")
            except ValueError as q:
                print("WARNING!",q)   

        elif x==3:
            if not a.tasks:
                print("Task list is Empty")
            else:
                print("\n All Tasks :")
                a.list_all_tasks()


        elif x==4:
            if not a.tasks:
                print("Task list is empty")
            elif not a.users:
                print("User list is empty")
            else:
                while True:
                    try:
                        task_id=int(input("\nEnter the task ID to assign = "))
                        if task_id not in a.tasks:
                            raise ValueError("Task ID is Invalid")
                        break
                    except ValueError as q:
                        print("WARNING!",q)


                while True:
                    try:
                        user_id=int(input("Enter the user ID to assign = "))
                        if user_id not in a.users:
                            raise ValueError("User ID is Invalid")
                        break
                    except ValueError as q:
                        print("WARNING!",q)

                a.assign_task_to_user(task_id,user_id)
                print("Assigned successfully")


        elif x==5:
            if not a.tasks:
                print("Task list is Empty")
            else:
                while True:
                    try:
                        task_id=int(input("\nEnter Task ID = "))
                        if task_id not in a.tasks:
                            raise ValueError("Invalid Task ID")
                        break
                    except ValueError as q:
                        print("WARNING!",q)
                
                task=a.tasks[task_id]
                print(f"Current Status ={task.status}")

                while True:
                    new_status=input("Enter new status [To Do,In Progress,Done] = ").capitalize()
                    if new_status not in ["To Do","In Progress","Done"]:
                        print("The Status in Invalid")
                    else:
                        task.update_status(new_status)
                        print("Status Updated")
                        

        elif x==6:
            if not a.tasks:
                print("Task List is empty")
            else:
                while True:
                    try:
                        task_id=int(input("\nEnter Task ID = "))
                        if task_id not in a.tasks:
                            raise ValueError("Invalid Task ID")
                        break
                    except ValueError as q:
                        print("WARNING!",q)
                task=a.tasks[task_id]
                print(f"Current Priority = {task.priority}")

                while True:
                    new_priority=input("Enter new priority [Low,Medium,High] = ").capitalize()
                    if new_priority not in ["Low","Medium","High"]:
                        print("The priority is Invalid")
                    else:
                        task.update_priority(new_priority)
                        print("priority Updated")
                        break
                        

        elif x==7:
            if not a.tasks:
                print("Task List is Empty")
            elif not a.users:
                print("User list is Empty")
            else:
                while True:
                    try:
                        user_id=int(input("Enter the user ID to assign = "))
                        if user_id not in a.users:
                            raise ValueError("User ID is Invalid")
                        break
                    except ValueError as q:
                        print("WARNING!",q)
                 
                a.list_task_by_user(user_id)

        elif x==8:
            if not a.tasks:
                print("Task List is Empty")
            else:
                while True:
                    status=input("\nEnter the Status [To Do,In Progress,Done]= ")
                    if status not in ["To Do","In Progress","Done"]:
                        print("Invalid Status")
                    else:
                        a.list_tasks_by_status(status)
                        break

        elif x==9:
            if not a.tasks:
                print("Task List is Empty")
            else:
                while True:
                    try:
                        task_id=int(input("\nEnter the Task ID = "))
                        if task_id not in a.tasks:
                            raise ValueError("Invalid Task ID")
                        break
                    except ValueError as q:
                        print("WARNING!",q)
 
                a.get_task(task_id)

        elif x==10:
            if not a.tasks:
                print("Task list is Empty")
            else:
                while True:
                    try:
                        task_id=int(input("\nEnter the Task ID = "))
                        if task_id not in a.tasks:
                            print("Invalid Task ID")
                        break
                    except ValueError as q:
                        print("WARNING!",q)
                a.delete_task(task_id)
                print("Task deletion successful")
        
        elif x==11:
            print("\nTask Management System Closed")
            break

        else:
            print("\nInvlaid .Please Try Again")
        

if __name__ == "__main__":
    main()
