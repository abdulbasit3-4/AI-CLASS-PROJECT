name=input('Enter your name:')
age=int(input('Enter your age:'))
ticket=input('do you have a ticket?(yes/no):')
# Level1
if age>=13 and ticket.lower()=="yes":
    print(f'{name},you passed level1!')
    # level2
    banned=input('are you banned?(yes/no):')
    VIP=input('Are you a VIP?(yes/no):')
    if banned.lower()=='yes':
        print(f'sorry {name},acsses denied')
    elif VIP.lower()=='yes' or age>=18:
        print(f'{name},you have full access!')
    else:
        print(f'{name},you have limited access')
else:
    print(f'{name},you have failed level1')
print('Game over')
