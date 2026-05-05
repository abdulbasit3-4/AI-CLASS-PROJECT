import random
select=random.randint(0,4)
mood=["sad","happy","depressed","angry","scared"]
print('your mood is',mood[select])
if mood[select]=='sad':
    print('try and cheer up by watching funny vidoes')
elif mood[select]=='happy':
    print('keep being positive!')
elif mood[select]=='depressed':
    print('please see a therapist, and cheer up')
elif mood[select]=='angry':
    print('smart people do not stay angry so calm down ooo!')
elif mood[select]=='scared':
    print('relax fear is all in your mind')
