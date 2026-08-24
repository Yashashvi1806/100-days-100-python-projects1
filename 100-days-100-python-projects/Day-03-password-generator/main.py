import random
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*()_+"
password = ""
for i in range (int(input("Enter the number of letters you want in your password: "))):
    password += random.choice(letters)
for i in range(int(input("Enter the number of numbers you want in your password: "))):
    password += random.choice(numbers)
for i in range(int(input("Enter the number of symbols you want in your password: "))):
    password += random.choice(symbols)
for i in range(int(input("Enter how many uppercase letters you want in your password: "))):
    password += random.choice(letters.upper())
for i in range(int(input("Enter how many lowercase letters you want in your password: "))):
    password += random.choice(letters.lower())
print(password)
