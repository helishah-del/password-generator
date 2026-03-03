import random
import sys

mpassl= 8
passl= int(input("Enter the length of the password: "))
if passl<mpassl:
    print("Minimum password length is 8. Restart process")
    sys.exit()

#collections of characters
lalp= "abcdefghijklmnopqrstuvwxyz"
ualp= "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
num= "1234567890"
ss= "!@#$%&"
coll= [lalp, ualp, num, ss]

#generating the password
password=[]
password.append(random.choice(lalp))
password.append(random.choice(ualp))
password.append(random.choice(num))
password.append(random.choice(ss))
for i in range(4, passl):
    random_coll= random.choice(coll)
    random_char= random.choice(random_coll)
    password.append(random_char)
random.shuffle(password)

#displaying the password
print("The password generated is: ")
for i in password:
    print(i, end="")