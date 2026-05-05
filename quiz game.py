name=input('enter your name')
print('welcome',name,'to the quiz game')
score=0
answer1=input('what is 5+5:')
if answer1=='10':
    print ('correct')
    print('amzing job',name)
    score+=1
else:
    print('wrong')
answer2=input('what is 15+5:')
if answer2=='20':
    print('correct')
    print('good job',name)
    score+=1
else:
    print('wrong')
answer3=input('what is the full meaning of NDLEA:')
if answer3.lower()=='national drug law enforcement agency':
    print('corect')
    print('you are very smart',name)
    score+=1
else:
    print('wrong')
answer4=input('what is 10+10:')
if answer4=='20':
    print('correct')
    score+=1
else:
    print('wrong')
answer5=input('what is 150+100')
if answer5=='250':
    print('correct')
    score+=1
else:
    print('incorrect')
print(name,'your final score is',score)
if score==5:
    print('Greaat job',name)
elif score=='3':
    print('ooohhh!!!!! so close')
else:
    print('dont give up')
    print('try again')
