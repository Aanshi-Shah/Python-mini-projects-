def to_do_task():
    tasks=[]
    print("-------- TO DO LIST --------")

    total=int(input("How many tasks you want to add?"))
    for i in range(1,total+1):
        task_name=input(f"Enter task {i}: ")
        tasks.append(task_name)
   
    print(f"\nYour today's tasks are:\n{tasks}")

    while True:
        operation=int(input("\nEnter 1 to add tasks, 2 to update task, 3 to remove task, 4 to view task,5 to exit: "))

        if operation == 1:
            new_task=input("Enter new task: ")
            tasks.append(new_task)
            print(f"Task '{new_task}' added successfully.")

        elif operation == 2:
            update_task=input("Enter the task name to update: ")
            if update_task in tasks:
                new_task=input("Enter the new task name: ")
                i=tasks.index(update_task)
                tasks[i] = new_task
                print(f"Task '{update_task}' updated successfully.")
            else:
                print("Task not found.")

        elif operation == 3:
            remove_task=input("Enter the task name to remove: ")
            if remove_task in tasks:
                i=tasks.index(remove_task)
                del tasks[i]
                print(f"Task '{remove_task}' removed successfully.")
            else:
                print("Task not found.")

        elif operation == 4:
            print(f"\nYour today's tasks are:\n{tasks}")

        elif operation == 5:
            print("Exiting the to-do list. Have a productive day!")
            break

        else:
            print("Invalid operation. Please try again.")

to_do_task()
