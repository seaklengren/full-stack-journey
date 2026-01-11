# The program allows user to be able to view task, add task and delete task

def view_task(tasks):
    return f'Your curent task is {tasks}'
def add_task():
    task = input("Enter your tasks: ")
    return task
def delete_task():
    task = input("Delete your task: ")
    return task
def confrimExit():
    user = input("Please confirm if you want to exit(Y/N)").lower()
    return user
   

def main():
    tasks = []
    print("____To Do List App________")
    print("SELECT 1 TO VIEW THE TASKS___")
    print("SELECT 2 TO VIEW THE ADD TASK___")
    print("SELECT 3 TO VIEW THE DELETE TASK___")
    print("SELECT 4 TO VIEW THE EXIT TASK___")

    while True:
        user = input("Please select the above manue(1,2,3,4): ")
        if user == '1':
            print(view_task(tasks))
            continue
        elif user == '2':
            tasks.append(add_task())
            continue
        elif user == '3':
            tasks.remove(delete_task())
        elif user == "4":
            exit_cofirmation = confrimExit()  
            if exit_cofirmation == 'y':
                break
            elif exit_cofirmation == 'n':
                continue
            else:
                return 'go the the first manu'   
        else:
            print("Please enter an valid input")
            continue
        
if __name__ == '__main__':
    main()
