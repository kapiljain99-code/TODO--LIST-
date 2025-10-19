# tasks = {}

# while True:
    
#     print("1. Add task")
#     print('2. View Tasks')
#     print('3. Remove task')
#     print('4. Exit')
#     operation   = int(input("Enter any opreration (1-4) : "))
    
#     if operation == 1 :
#         task_desc = input("enter your task : ")
#         task_id = len(tasks) + 1  #giving id to  each task in dictinoary 
       
#         tasks[task_id] = task_desc #storing in the dictionary 
#         print(f"Task {task_desc} added successfully with Id {task_id}!")
        
        
#     elif operation  == 2 :
#         if tasks == {}:
#             print('No Tasks ! ')
#         else:
#             for task_id , task_desc in tasks.items():
#                 print(f"{task_id}. {task_desc}")
            
            
            
            
#     elif operation == 3:
#         task_id = int(input("Enter the task id you want to remove."))
        
#         if task_id in tasks:
#             del tasks[task_id]
#             print(f'Task {task_id} removed successfully')
#         else: 
#             print('Task Not found !')
        
#     elif operation  == 4:
#         print('Exiting the to-do list . Goodbye :)')
        
     
#     else:
#         print("Invalid input !" )
        
        

#todo list : 


tasks = {}
print()
while True : 
    print("1 . adding data")
    print('2 . view ')
    print("3 . Deleting")
    print("4 . exit")
    
    operation  = int(input("Enter the operation you want to perform(1-4) : "))
    
    if operation  == 1:
        task_desc = input("Enter the task :")
        task_id = len(task_desc) + 1 #giving id to the data +1 because python intitally make list  start from '0'
        
        tasks[task_id] = task_desc
        print(f"Task '{task_desc}' added successfully!")
        print()
    
    elif operation == 2:
        if tasks == {}:
            print("No tasks hooray !")
        else:  
            print(tasks)
        
    elif operation == 3:
        task_id = int(input('Enter the task id you want to delete : '))
        if task_id in tasks:\
            del tasks[task_id]
        print(f'Task {task_desc} deleted successfully ! ')
        
    elif operation == 4:
        print("Exiting tasks list ! .........")
        break
        
            
        
        