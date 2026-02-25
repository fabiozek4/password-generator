import random
import string

letters = list(string.ascii_letters)
numbers = list(string.digits)
symbols = list("!@#$%^&*()-_+=}{[]|:;<>.,?/")

print("Welcome to the Password Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))

# Gjenerimi i passwordit

password_list =[]

for char in range(0, nr_letters):
    password_list.append(random.choice(letters))

for char in range(0, nr_numbers):
    password_list.append(random.choice(numbers))

for char in range(0, nr_symbols):
    password_list.append(random.choice(symbols))

print(password_list) # i bne prit sipas radhes qe kemi zgjoedhur ne 
random.shuffle(password_list) # i perzien ne order jo te rregullt
print(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is: {password}")

# strong medium apo weak 
length = len(password)
if length < 8:
    print("Password strength: Weak")
elif length > 12:
    print("Password strength: Strong")
else:
    print("Password strength: Medium")

