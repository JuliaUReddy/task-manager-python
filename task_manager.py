tasks = []

def load_tasks():
    try: 
        with open("tasks.txt", "r") as file:
            for line in file:
                name,done = line.strip().split("|")
                tasks.append({"name": name, "done": done == "True"})
    except FileNotFoundError:
        pass

load_tasks()

def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            line = f"{task["name"]}|{task["done"]}\n"
            file.write(line)


def add_task():
    print("Enter [done] if you are done entering your tasks")
    while True:
        
        name = input("Enter the task: ")
        if name == "done":
            break
        tasks.append({"name": name, "done": False})
        print("Task Added")
        

def list_tasks():
    status = ""
    if not tasks:
        print("No tasks yet!")
        return
    for i,task in enumerate(tasks):
        status = "✅" if task["done"] else "❌"
        print(f"{i}. {task["name"]} {status}")

def mark_complete():
    list_tasks()
    print(f"Enter [-1] when you are done marking ")
    try: 
        while True:
            index = int(input("Enter the number of task thats needs to marked complete \n"))
            if index == -1:
                break
            tasks[index]["done"] = True
            print(f"Your have marked your task {index} competed.")
    except:
        print(f"\n invalid choice\n")

def delete_task():
    list_tasks()
    print(f"Enter [-1] when you are done deleting ")
    try: 
        while True: 
            index = int(input("Enter the number of task thats needs to deleted \n"))
            if index == -1:
                break
            tasks.pop(index)
            print(f"Your task {index} has been deleted")
    except:
        print(f"\n invalid choice")

while(True):
    choice = input("\n A: Add  L: List  M: Check Mark  D:Delete  X: Exit\n").upper()
    if choice == "A":
        add_task()
        save_tasks()
    elif choice =="L":
        list_tasks()
    elif choice == "X":
        break
    elif choice == "M":
        mark_complete()
        save_tasks()
    elif choice == "D":
        delete_task()
        save_tasks()
    else:
        print("Invalid Choice")
    

