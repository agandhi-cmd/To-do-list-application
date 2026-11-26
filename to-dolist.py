ToDoList = []
finish = False
while not finish:
    task = input("Enter a task: or 'done' to stop:")
    task.lower()
    if task != "done":
        ToDoList.append(task)
    finish = True

list = "\n".join(ToDoList)
print(list)


user = input("would you like to remove, add or delete whole list or are you done ")
user.lower()
while user != "done":
    if user == "remove":
        index = input("What would you like to remove ")
        ToDoList.remove(index)
        print(f"Successfully removed {index}")
        print(ToDoList)
    elif user == "add":
        task = input("Enter your task: ")
        ToDoList.append(task)
        print(f"Successfully added {task}")
        print(ToDoList)
    else:
        ToDoList.clear()
        print("Successfully cleared")
        print(ToDoList)