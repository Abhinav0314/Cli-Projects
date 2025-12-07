tasks = []
def add_task():
    try:
        title = input('Please enter the task title.').strip()
        if not title:
            raise ValueError('Task title can not be empty.')
        description = input('Please enter the task description.').strip()
        priority = input('Please enter the task priority').strip().lower() or 'low'
        deadline = input('Please enter the task deadline').strip()
        task = {
        'title' : title,
        'description' : description,
        'priority' : priority,
        'deadline' : deadline,
        'status' : 'pending',
        }
        tasks.append(task)
        print(f'The task {task['title']} has been added successfully.')
    except ValueError as unknown_error:
        print(f'{unknown_error} has occured while adding.')
def display_tasks():
    if not tasks:
        print('Ther is no task to display.')
    else:
        for i, task in enumerate(tasks, 1):
            print(f'{i}.Title : {task['title']}, Description : {task['description']}, Priority : {task['priority']}')
def edit_task():
    display_tasks()
    if not tasks:
        print('There is no tasks to display.')
    try:
        task_index = int(input('Please enter the task number to edit.')) - 1
        if task_index < 0 or task_index >= len(tasks):
            raise IndexError('You have entered invalid task number.')
        new_title = input('Please enter the new task(optional).')
        new_description = input('Please enter the new task description (optional).')
        new_priority = input('Please enter the new task priority (optional, Low, Medium, High).')
        new_deadline = input('Please enter the new deadline (optional).') or None
        new_status = input('Please enter the new task progress (Pending/Completed) (optional).')
        if new_title:
            tasks[task_index]['title'] = new_title
        if new_description:
            tasks[task_index]['description'] = new_description
        if new_priority:
            tasks[task_index]['priority'] = new_priority
        if new_deadline:
            tasks[task_index]['deadline'] = new_deadline
        if new_status:
            tasks[task_index]['status'] = new_status
        print(f'Task {tasks[task_index]["title"]} has been updated successfully.')
    except ValueError:
        print('An Unexpectd error has been occurred while updating.')
def mark_task_complete():
    display_tasks()
    try:
        task_index = int(input('Please enter the task number to mark as complete.')) - 1
        if 0 <= task_index < len(tasks):
            tasks[task_index]['status'] = 'completed'
            print(f'Task {tasks[task_index]["title"]} has been marked as complete.')
        else:
            print('The task number is invalid.')
    except ValueError:
        print('Invalid input. Please enter a valid task number.')
def delete_task():
    display_tasks()
    if not tasks:
        print('There is no task to delete.')
    try:
        task_index = int(input('Please enter a task number to delete.')) - 1
        if 0 <= task_index < len(tasks):
            removed_task = tasks.pop(task_index)
            print(f'Task {removed_task["title"]} has been deleted successfully.')
        else:
            print('The task number is invalid.')
    except ValueError:
        print('Invalid input. Please enter a valid task number.')
def main():
    while True:
        print('TASK MANAGER MENU')
        print('1. Add Task')
        print('2. Display Tasks')
        print('3. Edit Task')
        print('4. Mark Task Complete')
        print('5. Delete Task')
        print('6. Exit')
        try:
            choice = input('Please enter your choice (1-6).')
            if choice not in ['1','2','3','4','5','6']:
                raise ValueError('Invalid choice. Please enter a valid choice between 1 to 6.')
            if choice == '1':
                add_task()
            elif choice == '2':
                display_tasks()
            elif choice == '3':
                edit_task()
            elif choice == '4':
                mark_task_complete()
            elif choice == '5':
                delete_task()
            elif choice == '6':
                print('Exiting the program.')
                break
            else:
                print('Invalid choice. Please enter a valid choice.')
        except ValueError:
            print('Invalid input. Please enter a valid choice.')
main()