import random
caracteres="qwertyuiopasdfghjklzxcvbnm1234567890"
quantity=int(input("how many characters do you want in your password"))
password=""
print(quantity)
for i in range(quantity):
    r=random.choice(caracteres)
    password+=r
print("the password is",password)


