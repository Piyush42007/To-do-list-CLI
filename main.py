
def todo_list():
      while True:
            print("\n!!! TO-DO LIST !!!\n")
            print("""1. VIEW TASK\n2. ADD TASK\n3. DELETE TASK\n4. EXIT\n""")

            try:
                  user_choice = int(input("Enter Your Choice(ex- 1,2,3,4): "))
            except ValueError:
                  print("Invalid input")
                  continue

            if user_choice == 1:
                  view_task()
            elif user_choice == 2:
                  add_task()
            elif user_choice == 3:
                  delete_task()
            elif user_choice == 4:
                  break
            else:
                  print("Choose 1 to 4 only")
            
def view_task():
      with open("Task.txt","r") as f:
            tasks = f.read()
      if not tasks:
            print("No tasks available")
      else:
            print(tasks)

def add_task():
      task = input("Enter your Task: ")
      if not task.strip():
            print("Task cannot be empty")
            return

      with open("Task.txt","a") as f:
            f.write(f"{task}\n")
      print("Task Added!")

def delete_task():
# read tasks file
      with open("Task.txt","r") as f:
            tasks = f.readlines()

# check if its empty
      if not tasks:
            print("No tasks available")
            return
# print tasks with numbering
      for i,task in enumerate(tasks):
            print(f"{i+1}. {task}",end="")
      print("")
      
#check user input to delete task
      try:
            del_task = int(input("Choose a Task to delete(ex- 1,2,3): "))
            
      except ValueError:
             print("Invalid input")
             return
      
# check input is in correct range
      if 1 <= del_task <= len(tasks) :
      # remove task
                  tasks.pop(del_task-1)

      # rewrite updated tasks in task file
                  with open("Task.txt", "w") as f:
                        for task in tasks:
                              f.write(task)
                  print("Task deleted!")
      else:
           print("Invalid input")
            



todo_list()