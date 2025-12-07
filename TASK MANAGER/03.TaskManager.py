tasks = []
def add_tasks(title, description, priority = 'low', deadline = None):
    task = {
        'title': title,
        'description': description,
        'priority': priority,
        'deadline': deadline,
        'status' : 'pending'
    }
    tasks.append(task)
def display_tasks():
    if not tasks:
        print('No tasks to display')
    else:
        for i,task in enumerate(tasks,1):
            print(f'{i}.Title : {task['title']}, Description : {task['description']}, Priority : {task['priority']}')
def edit_tasks(task_index, new_title = None, new_description = None, new_priority = None,new_deadline = None):
    if new_title:
        tasks[task_index]['title'] = new_title,
    if new_description:
        tasks[task_index]['description'] = new_description,
    if new_priority:
        tasks[task_index]['priority'] = new_priority,
    if new_deadline:
        tasks[task_index]['deadline'] = new_deadline,
def delete_task(task_index):
    del tasks[task_index-1]
def mark_task_complete(task_index):
    if 0 <= task_index <= len(tasks):
        tasks[task_index]['status'] = 'complete' if tasks[task_index]['status'] == 'pending' else 'pending'
def filter_priority(priority):
    filtered_task = list(filter(lambda task : task['priority'] == priority, tasks))
    if not filtered_task:
        print(f'No task with priority {priority}')
    else:
        for i, task in enumerate(filtered_task, 1):
            print(f'{i}. Title : {task["title"]}, Description : {task['description']}, Priority : {task['priority']}')

add_tasks('Lab Today','Make people wait for lab','high','2024-11-15')
add_tasks('Lab Tonight','Make people wait for lab','high','2024-11-15')
display_tasks()
edit_tasks(1,'There is lab today',new_priority='low')
print('After changes.')
display_tasks()
delete_task(0)
print('After Deleting.')
display_tasks()
print('After Filetring by priority.')
filter_priority('high')