import os

print('This is todo list!')

while True:
    print('What do you want to do? (add/read/delete/mark complete/quit)')
    a = input().lower().strip()

    if a == 'quit':
        break

    elif a == 'add':
        print('Please write the name of the task:')
        b = input().strip()
        with open('data.txt', 'a') as file:
            file.write(b + '/0\n')

    elif a == 'read':
        if not os.path.exists('data.txt'):
            print('No tasks yet.')
            continue
        with open('data.txt', 'r') as file:
            lines = file.readlines()
        if not lines:
            print('No tasks yet.')
        for line in lines:
            parts = line.strip().split('/')
            name = parts[0]
            status = parts[1] if len(parts) > 1 else '0'
            status_text = 'DONE' if status == '1' else 'not done'
            print(f'- {name} [{status_text}]')

    elif a == 'mark complete':
        print('Please write the name of the task you completed:')
        b = input().strip().lower()
        with open('data.txt', 'r') as file:
            lines = file.readlines()
        found = False
        new_lines = []
        for line in lines:
            parts = line.strip().split('/')
            name = parts[0]
            if name.lower() == b:
                new_lines.append(name + '/1\n')
                found = True
            else:
                new_lines.append(line)
        if found:
            with open('data.txt', 'w') as file:
                file.writelines(new_lines)
            print('Task marked as complete.')
        else:
            print('No task with that name.')

    elif a == 'delete':
        print('Please write the name of the task you want to delete:')
        b = input().strip().lower()
        with open('data.txt', 'r') as file:
            lines = file.readlines()
        found = False
        new_lines = []
        for line in lines:
            name = line.strip().split('/')[0]
            if name.lower() == b:
                found = True
            else:
                new_lines.append(line)
        if found:
            with open('data.txt', 'w') as file:
                file.writelines(new_lines)
            print('Task deleted.')
        else:
            print('No task with that name.')

print('Thanks for using the todo list!')