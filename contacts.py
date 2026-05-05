#creat empty dictionary
contacts={}
while True:
    print('\n PHONE CONTACTS APP')
    print('1.ADD CONTACT')
    print('2.VIEW CONTACT')
    print('3.SEARCH CONTACT')
    print('4.DELETE CONTACT')
    print('5.EXIT')
    choice=input('choose option:')
    #ADD CONTACTS
    if choice=='1':
        name=input('Enter name:').lower()
        phone=input('Enter phone number:')
        if name in contacts:
            print('contacts already exits')
        else:
            contacts[name]=phone
            print('contact added')
    #VIEW CONTACTS
    elif chioce=='2':
        if len(contacts)==0:
            print('no contacts yet!')
        else:
            print('your contacts:')
            for name in contacts:
             print(name,":",contacts [name])
    #SEARCH CONTACTS
    elif chioce=='3':
        name=input('Enter name to search:').lower()
        if name in contacts:
            print(nmae,':',contacts[name])
        else:
            print('contact not found')
    #DELETE CONTACT
    elif chioce=='4':
        name=input('Enter name to delete')
        if name in contacts:
            del contacts[name]
            print('contact deleted')
        else:
            print('contact not found')
    #EXIT
    elif chioce=='5':
        print('Good bye')
        break
    #INVALID INPUT
    else:
        print('invalid option! try again')
      
