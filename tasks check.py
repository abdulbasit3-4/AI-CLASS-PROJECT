import random
select=random.randint(0,4)
tasks=["studied","prayed","cleaned","exersed","cooked"]
action=input(f'have you {tasks[select]} (yes/no):')
if action.lower()=='no':
    print(f'you must complete{tasks[select]}today')
else:
    print(f'good job',{tasks[select]},'is very important keep it up')
