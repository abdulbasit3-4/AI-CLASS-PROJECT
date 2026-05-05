money=int(input('How much money do you have?'))
print('\n welcome to the shop ')
#Item 1
Item1=input('Do you want to buy rice for $50000? (yes/no):').lower()
if Item1=='yes':
  if money>=5000:
       money= money-5000
       print('you bought rice')
else:
    print('Not enough money')
print('money left:',money)
#item 2
item2=input('do you want to buy shoes for $15,000?(yes/no):').lower()
if item2=='yes':
  if money>=15000:
       money= money-15000
       print(' you bought shoes')
else:
    print('Not enough money')
print('money left:',money)
#item 3
item3=input('do you want to buy snacks for $2000? (yes/no):').lower()
if item3=='yes':
  if money>=2000:
       money=money-2000
       print('You bought snacks!')
else:
    print('not enough money!')
print('\n Shopping finished!')
print('final money left:',money)
        
