age=int(input('enter your age:'))
ticket=input('do you have a ticket?(YES/NO)')
if age>=13 and ticket.lower()=='yes':
    print ('you can enter the game')
else:
    print('acsses denied')
