from main import add_task, view_tasks, update_task, delete_task, task_status, search_task

while True:

 print("\n===== TODO APPLICATION =====")
 print("1. Add Task")
 print("2. View Tasks")
 print("3. Update Task")
 print("4. Delete Task")
 print("5. Task Status")
 print("6. Search Task")
 print("7. Exit")

 try:
     choice = input("Enter Your Choice:")

     if choice == "1":
         add_task()

     elif choice == "2":
         view_tasks() 

     elif choice == "3":
         update_task()

     elif choice == "4":
          delete_task()

     elif choice == "5":
         task_status()

     elif choice == "6":
         search_task()

     elif choice == "7":
        print("Thank You for Using TODO App!")
        break

    

     else:
        print("Invalid Choice!")

 except ValueError:
    print("Please Enter a Valid Input!")