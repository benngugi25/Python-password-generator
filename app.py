import string
import secrets

# Ask the user password length
length=int(input("What is your required length password length:"))


# Ask user characters to include in the password
user_lower=input("Include lowercase letters? Y/N: ").lower()=="y"
user_upper=input("Include uppercase letters? Y/N:").lower()=="y"
user_symbols=input("Include symbols? Y/N:").lower()=="y"
user_numbers=input("Include numbers? Y/N:").lower()=="y"

# Build a pool of allowed characters based on choices
pool=""

if user_lower:
     pool+=string.ascii_lowercase   #abcdefghijklmnopqrstuvwxyz
if user_upper:
    pool+=string.ascii_uppercase    #ABCDEFGHIJKLMNOPQRSTUVWXYZ
if user_numbers:
    pool+=string.digits             #1234567890
if user_symbols:
    pool+=string.punctuation        #!@#$%^&*()
    
#Safety check

if length<6:
    print("Password is too short")
    raise SystemExit
if pool=="":
    print("You have not selected any characters!")
    raise SystemExit


#Ensure the password can fit at least 1 from each selected type

required=[]
if user_lower:
    required.append(secrets.choice(string.ascii_lowercase))
if user_numbers:
    required.append(secrets.choice(string.digits))
if user_symbols:
    required.append(secrets.choice(string.punctuation))
if user_upper:
    required.append(secrets.choice(string.ascii_uppercase))
    
if length<len(required):
    print(f"Password is too short!.You selected {len(required)}")
    raise SystemExit

#Fill the rest of the password with random characters from the full pool


password_char=required[:]         #Starts with the selected order first
    
for i in range(length-len(required)):
    password_char.append(secrets.choice(pool))
    
    #Shuffle so required characters aren't always at the front
    secrets.SystemRandom().shuffle(password_char)
    
    
    #Turn the list of characters into a single string password
    
password="".join(password_char)


print(f"Your generated password is:{password}")
