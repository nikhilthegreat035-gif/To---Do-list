tasks = []




while True:
    
    print("===== TO-DO LIST =====\n1. Add Task\n2. View Tasks\n3. Remove Task\n4. Exit")
    choice = input("Enter your choice: ").capitalize()
    if choice == "1":
        task = input("enter you task :")
        tasks.append(task)
        print(tasks)
    
    if choice == "2":
        print(tasks)

    if choice == "3":
        print(tasks)
        delete = int(input("Enter task to be deleted :"))
        tasks.pop(delete - 1)
        print(tasks)    


    if choice == "4":
        print("Thank You, You are Exited")
        break