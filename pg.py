import secrets

def password_generator(passl):
    #length of password needed
    mpassl= 8
    if passl<mpassl:
        raise Exception("Minimum password length is 8. Weak password. Restart process")

    #strength checker
    if passl<12:
        strength= "Moderate"
    else: 
        strength= "Strong"

    #collections of characters
    lalp= "abcdefghijklmnopqrstuvwxyz"
    ualp= "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    num= "1234567890"
    ss= "!@#$%&"
    coll= [lalp, ualp, num, ss]

    #generating the password
    password=[]
        #making sure atleast 1 char of each collection is present in password
    password.append(secrets.choice(lalp))
    password.append(secrets.choice(ualp))
    password.append(secrets.choice(num))
    password.append(secrets.choice(ss))
        #filling the rest of the characters
    for i in range(4, passl):
        random_coll= secrets.choice(coll)
        random_char= secrets.choice(random_coll)
        password.append(random_char)
        #Shuffling the password, fisher-yates algorithm
    for i in range(len(password)-1,0,-1):
        j=secrets.randbelow(i+1)
        password[i], password[j]= password[j], password[i]


    #returning the password
    final_pass= "".join(str(n) for n in password)
    return(final_pass, strength)