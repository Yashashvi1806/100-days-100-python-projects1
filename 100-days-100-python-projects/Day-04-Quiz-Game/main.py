question_1 = "What is the capital of India?"
question_2 = "What is the capital of Maharashtra?"
a = "bhopal"
b = "mumbai"
c = "delhi"
d = "banglore"
e = "mumbai"
f = "delhi"
g = "bhopal"
h = "banglore"
print(question_1)
print("A.",a)
print("B.",b)
print("C.",c)
print("D.",d)
attempts = 0
score = 0
while True:
    user_ans = input("Enter your answer: ")
    user_ans = user_ans.lower()
    if user_ans == a:
     print("Incorrect , try again")
     attempts+=1
    elif user_ans == b:
      print("Incorrect , try again")
      attempts+=1
    elif user_ans == d:
      print("Incorrect , try again")
      attempts+=1
    else:
     print("Correct")
     attempts+=1
     score =1
     break
print(f"You take {attempts} attempts ")
print(question_2)
print("A.",e)
print("B.",f)
print("C.",g)
print("D.",h)
while True:
    user_ans = input("Enter your answer: ")
    user_ans = user_ans.lower()
    attempts =+1
    if user_ans == f:
     print("Incorrect , try again")
    elif user_ans == g:
      print("Incorrect , try again")
    elif user_ans == h:
      print("Incorrect , try again")
    else:
     print("Correct")
     score =2
     break
print(f"You take {attempts} attempts ")
print(f"Your score is {score}/2")


