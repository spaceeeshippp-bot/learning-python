# To do list programm in python
tasks = list()
# 1. Add Tasks
def add_task():
    add_task= input('Enter Task : ')
    tasks.append(add_task)
    
def view_task():
    print('\n-----> Your Tasks <-----\n')
    
    for index, task in enumerate(tasks, start=1):
        print(f'Task: {index}. {task}')
        
    print('\n-----> Your Tasks <-----\n')
        
def delete_task():
    
    print('\n-----> Your Tasks <-----\n')
    
    for index, task in enumerate(tasks, start=1):
        print(f'Task: {index}. {task}')
        
    toDelete= int(input('Enter the task number: '))
    tasks.remove(tasks[toDelete - 1])
    print(f'\nTasks Left: {tasks}')
    
print('==== Taks Manager ====')
options= ['Add Task', 'View Tasks', 'Remove Task', 'Exit']

    
while True:
    
    for i, option in enumerate(options, start=1):
        print(f'{i}. {option}')
    
    choose_options= input('Choose an Option: ')
    
    if choose_options=="4":
        break
    elif choose_options=="1":
        add_task()
    elif choose_options=="2":
        view_task()
    elif choose_options=="3":
        delete_task()
    else:
        print('Invalid Arguments.')

