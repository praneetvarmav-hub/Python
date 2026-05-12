import os
def add_task():
   task=input("enter the task: ")
   if os.path.exists("tasks.txt"):
       f=open("tasks.txt","r")
       line=f.readlines()
       line.append(task+ "\n")
       with open("tasks.txt","w")as f:
           f.writelines(line)
       
       
       f.close()
   else:
       f=open("tasks.txt","w")
       f.write(task)
       f.seek(0)
       f.close()
def view_tasks():
    if os.path.exists("tasks.txt"):
       f=open("tasks.txt","r")
       content=f.readlines()
       print(content +"\n")
    else:
        print("no tasks recorded")
        
def complete_task():
        if os.path.exists("tasks.txt"):
            view_tasks()
            com=input("enter the task that you completed doing: ")
            r="[✓]"
            with  open("tasks.txt","r") as f :
                lines= f.readlines()
            for i in lines:
                if i==com:
                   i=r+com
                else:
                    None
            with  open("tasks.txt","w") as f:
                f.writelines(lines)
                f.seek(0)
        else:
         print("no file exists")
        
def delete_task():
    if os.path.exists("tasks.txt"):
        view_tasks()
        delete=input("enter the task to delete : ")
        with  open("tasks.txt","r") as f:
                lines=f.readlines()
        if delete in lines:
            lines.remove(delete)
        with  open("tasks.txt","w") as f:
               f.writelines(lines)
               f.seek(0)
    else:
        print("no file exists")
    
            
print("1. Add Task")
print("2. View Tasks")
print("3. Complete Task")
print("4. Delete Task")
print("5. Exit")
n=int(input("enter the number to perform appropriate action: "))
if n==1:
    add_task()
if n==2:
    view_tasks()
if n==3:
    complete_task()
if n==4:
    delete_task()
else:
    None