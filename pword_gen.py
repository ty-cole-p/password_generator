import random

def password_generator():
   print('Welcome to Password Generator')
   
   chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@£$%^&*().,?0123456789'

   number = input('How many passowrds would you like?: ')
   number = int(number)

   length = input('How many characters would you like for each password?: ')
   length = int(length)

   print ('Here are your passwords:')

   
   for pwords in range(number):
     passwords = ''
     for c in range(length):
        passwords = passwords + random.choice(chars)
   print(passwords)


password_generator()





