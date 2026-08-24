name = input("Name: ")
monthly_budget = float(input("Monthly budget: "))
num_expenses = int(input("How many expenses do you want to enter?: "))
expenses = []
categories = set()
for i in range(num_expenses):
    expense = float(input("Enter expenses: "))
    expenses.append(expense)
    category = input("Enter expense category: ")
    categories.add(category)
total_amount_spent= sum(expenses)
remaining_budget = (monthly_budget-total_amount_spent)
average_expense = (total_amount_spent/num_expenses)
highest_expense = max(expenses)
lowest_expense = min(expenses)
print("\n--Expense Summary--")
print("Total expenses:", expenses)
print("Total amount spent :", total_amount_spent)
print("Remaining budget:",remaining_budget)
print("Average expense:",average_expense)
print("Highest expense:",highest_expense)
print("Lowest expense:",lowest_expense)
print("Categories:",categories)
if total_amount_spent <= monthly_budget:
    print("You are within your budget")
    print("Remaining budget:",remaining_budget)
else:
    print("You are over your budget")
    exceeded_budget = (total_amount_spent-monthly_budget)
    print("Exceeded budget:",exceeded_budget)




