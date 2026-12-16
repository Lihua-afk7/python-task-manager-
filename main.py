# command line task manager app


# list tasks

def list_tasks(tasks):
    for task in tasks:
        print(f"[{task}]")

def add_tasks(task):
    
    tasks.append(task)

def delete_tasks(task):
    tasks.remove(task)

# main
is_active = True
tasks = [] 

while(is_active):
    print("Task Manager v1")
    command = (input("1.List Tasks\n2.Add Task\n3.Delete Task\n4.Exit\n>"))
    print("")
    match command:
        case "add":
            task = input("\nEnter your task: ")
            
            if(task in tasks):
                print("Task already listed.")
            else:    
                add_tasks(task)
                print("Task added.")
        case "list":
            print("-----------------")
            print("Current Tasks:\n")
            list_tasks(tasks)
            print("-----------------")
        case "delete":
            task = input("\nEnter your task: ")
            if task in tasks:
                delete_tasks(task)
                print("Task deleted.")
            else:
                print("Task does not exist.")

            
        case "exit":
            is_active = False
        case _:
            print("Invalid Command")

    print("")        
    print("================================")

 

