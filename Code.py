#Here we are making a to-do list using Python
def task():
    tasks = [] #empty list
    print("Welcome to Task Management")
    try:
        task_val = int(input("How many task of the day: "))
    except ValueError:
        print("Please enter valid value")
        return    

    for i in range(1, task_val + 1):
        val = input(f"Enter task {i}: ").strip()

        tasks.append(val)
    print("...Your to-do list is ready...")

    while True:
        try:
            changes = int(input("1. View list\n2. Add task\n3. Update task\n4. Delete task\n5. Exit\nEnter here: "))
        
            if changes == 1:
                print("Have a look to your list")
                print(f"{tasks}") 
            
            elif changes == 2:
                add = input("Add task: ").strip()
                tasks.append(add)
                print("...Task have been added successfully...")
            
            elif changes == 3:
                updated_val = input("Enter the task you want to update: ").strip()
                if updated_val in tasks:
                    update = input("Enter new task: ").strip()  
                    ind = tasks.index(updated_val)
                    tasks[ind] = update
                    print("...List have been updated successfully...")
                else:
                    print("...This task is not in the list...")
               
            elif changes == 4:
                delete = input("Which task you want to delete: ").strip() 
                if delete in tasks:
                    ind = tasks.index(delete)
                    # tasks.pop(delete)
                    del tasks[ind]  
                    print(f"...Task have been deleted successfully...") 
                else:
                    print("...The task you want to delete is not in the list...")
            
            elif changes == 5:
                print("Closing tasks list...")  
                break 
            else:
                print("Invalid Choice, try again")
        except ValueError:
            print("Enter valid value")   
                     

task()
