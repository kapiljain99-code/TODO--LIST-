tasks = {}

while True:
    
    print("1. Add task")
    print('2. View Tasks')
    print('3. Remove task')
    print('4. Exit')
    operation   = int(input("Enter any opreration (1-4) : "))
    
    if operation == 1 :
        task_desc = input("enter your task : ")
        task_id = len(tasks) + 1  #giving id to  each task in dictinoary 
       
        tasks[task_id] = task_desc #storing in the dictionary 
        print(f"Task {task_desc} added successfully with Id {task_id}!")
        
        
    elif operation  == 2 :
        if tasks == {}:
            print('No Tasks ! ')
        else:
            for task_id , task_desc in tasks.items():
                print(f"{task_id}. {task_desc}")
            
            
            
            
    elif operation == 3:
        task_id = int(input("Enter the task id you want to remove."))
        
        if task_id in tasks:
            del tasks[task_id]
            print(f'Task {task_id} removed successfully')
        else: 
            print('Task Not found !')
        
    elif operation  == 4:
        print('Exiting the to-do list . Goodbye :)')
        
     
    else:
        print("Invalid input !" )
        
        


            
        
        
