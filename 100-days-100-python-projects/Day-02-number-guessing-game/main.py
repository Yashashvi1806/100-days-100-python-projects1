import random
secret_number = random.randint(1,100)
attempts = 0
while True:
    user_number = int(input("Guess the number: "))
    attempts+=1
    if secret_number < user_number:
     print("Too high!")
    elif secret_number>user_number:
     print("Too low!")
    else:
     print("Correct!")
     break
print (f"You guesses it in {attempts} attempts!")
     
