import os
def UI():
    print("====== To Do List ======")
    print("1-view tasks") 
    print("2-add task") 
    print("3-delete task") 
    print("4-save tasks") 
    print("5-quit")

def view_tasks():
    try:
        with open("todo.txt","r")as file:
            nothing=file.readlines()
            if not nothing :
                print("there is no tasks!")
            else :
                for i ,line in enumerate(nothing,start=1,):
                    print(f"{i}-{line.strip()}")
    except FileNotFoundError:
        print("ther is no tasks yet!")

                

def add_task():
    with open("todo.txt","a")as file:
        file.writelines(input("add a task: ").strip(" ")+"\n")
        print("task added!")



def delet_task():
    try:
        with open("todo.txt","r")as file:
            tasks=file.readlines()
            if not tasks:
                print("no tasks to be deleted!")
            else:
                for i,task in enumerate(tasks,start=1):
                    print(f"{i}-{task.strip()}")
                deleted=int(input("enter the number of tha task you want to delet: "))
                if deleted>len(tasks)or deleted<1:
                    print ("invalid number")
                else:
                    tasks.pop(deleted-1)
                    with open("todo.txt","w") as file:
                        file.writelines(tasks)
                    print("task is deleted!")
    except FileNotFoundError:
        print("no file exsite")
    except ValueError:
        print("invaild number")



def save_task():
    try:
        if not os.path.exists("todo.txt"):
            open("todo.txt").close()
        print("task is saved!")
    except FileNotFoundError:
        print("cant save an empty file")



def start():
    try:
        num = int(input("pick a number: "))
        match num:
            case 1:
                view_tasks()
            case 2:
                add_task()
            case 3:
                delet_task()
            case 4:
                save_task()
            case 5:
                quit("program end")
            case _:
                print("invailid number! pick a number from 1-5")
    
    except ValueError:
        print("please enter a vaild number")
    

def main():
    UI()
    while start:
        start()


if __name__=="__main__":
    main()
