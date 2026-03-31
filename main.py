people = []
expenses = {}

n = int(input("Enter number of people: "))

for i in range(n):
    name = input("Enter name: ")
    people.append(name)
    expenses[name] = 0

m = int(input("Enter number of expenses: "))

for i in range(m):
    payer = input("Who paid: ")
    amount = float(input("Amount: "))
    expenses[payer] += amount

print("\n--- Expenses ---")
for person in expenses:
    print(person, "paid", expenses[person])

total = sum(expenses.values())
share = total / len(people)

print("\nTotal Expense:", total)
print("Each person should pay:", share)

balances = {}

for person in expenses:
    balances[person] = expenses[person] - share

print("\n--- Balances ---")
for person in balances:
    print(person, ":", balances[person])
debtors = []
creditors = []

for person in balances:
    if balances[person] < 0:
        debtors.append([person, -balances[person]])
    elif balances[person] > 0:
        creditors.append([person, balances[person]])

print("\n--- Settlements ---")

i = 0
j = 0

while i < len(debtors) and j < len(creditors):
    debtor = debtors[i]
    creditor = creditors[j]

    amount = min(debtor[1], creditor[1])

    print(debtor[0], "pays", creditor[0], ":", amount)

    debtor[1] -= amount
    creditor[1] -= amount

    if debtor[1] == 0:
        i += 1
    if creditor[1] == 0:
        j += 1    