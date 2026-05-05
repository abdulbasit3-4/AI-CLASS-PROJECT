name=input('enter your name;')
score=int(input('enter your score:'))
if score >100:
    print ('invalid score')
elif score==100:
    print(f'{name}, perfect score you are a genius!!')
elif score >=80:
    print(f'{name},Grade:A')
    print('Exellent performance!')
elif score >=60:
    print(f'{name}Grade:B')
    print('Good job< improving!')
elif score >50:
    print(f'{name}Grade:c')
    print('you can do better')
else :
    print(f'{name}Grade:C')
    print('dont give up, you can do better')
