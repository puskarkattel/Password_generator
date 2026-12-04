import random # importing required modules
import string
#function to generate random password 
def password(len):
    chr= string.ascii_letters + string.digits + string.punctuation # combine letters,digitis and scepical characters
    # GEnerate and retun the password and getting required number of password throughlooping
    return "".join(random.choice(chr) for _ in range(len))
    #keep genertaing password until user exit
while True:
    passw= password(int(input("Enter Length of Password : ")))
    print(f"Your Password is : {passw}")
    choice= input("Generate another password?(n/y) : ")
    if choice != "y":
        print("program ended.")
        break
    # programe ended thanks 

