import random
print('WELCOME TO THE NUMBER GUESSING GAME')
print('I am thinking of a number between 1 and 5')
print('you have three atempts to guess it!\n')
# Generate secret_number
secret_number=random.randint(1,5)
#Attempt 1
guess1=int(input("attempt1-enter your guess (1-5):"))
if guess1==secret_number:
    print(f'\n AMAZING you guessed it on the first try!')
    print(f'the number was {secret_number}.you are a genius!')
else:
    #Give hint after first wrong guess
    if guess1<secret_number:
        print('too low')
    else:
        print('too high !')
    #Attempt2
    guess2=int(input('\n Attempt2 -try again:'))
    if guess2==secret_number:
             print(f'\n GOOD JOB! you got it on your second attempt!')
             print(f'the number was {secret_number}.well played!')
    else:
     #Give hint after second wrong guess
      if guess2<secret_number:
          print('still too low!')
      else:
          print('still too high!')
     #Attempt3 (final attempt)
      guess3= int(input('\n Attempt3 -last chance:'))
      if guess3==secret_number:
              print(f'\n Phew!you got it just in time!')
              print(f'The number was {secret_number}.close one!')
      else:
         #Game over -reveal the number
          print(f'\n Game over you ran out of Attempts!')
          print(f'the secret number was {secret_number}!')
          print('better luck next time!')
print('\n Thanks for playing!')
