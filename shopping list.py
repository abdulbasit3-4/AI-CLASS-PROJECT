shopping_list=[]
while True:
    print('\n SMART SHOPPING LIST')
    print('1.Add item')
    print('2.Remove item')
    print('3.View list')
    print('4.Clear list')
    print('5.Exit')
    choice=input('choose option:')
    #ADD ITEM
    if choice=='1':
        item=input('Enter item to add:').lower()
        shopping_list.append(item)
        print('item added')
    #REMOVE ITEM
    elif choice=='2':
        item=input('Enter item to remove:').lower()
        if item in shopping_list:
            shopping_list.remove(item)
            print('item removed')
        else:
            print('item not found')
    #VIEW LIST
    elif choice=='3':
        if len(shopping_list)=='0':
            print('your list is empty')
        else:
            print('your shopping list:')
            for item in shopping_list:
                print('-',item)
    #CLEAR LIST
    elif choice=='4':
        shopping_list.clear()
        print('list cleared')
    #EXIT
    elif choice=='5':
        print('good bye')
        break
    #INVALID INPUT
    else:
        print('invalid option! Try again:')
