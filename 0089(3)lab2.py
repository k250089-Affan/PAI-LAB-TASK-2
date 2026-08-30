transactions = [201, 202, 203, 201, 204, 202, 205, 203]

unique_transactions = set()
duplicates = set()

for transaction in transactions:

    if transaction in unique_transactions:
        duplicates.add(transaction)
    else:
        unique_transactions.add(transaction)


print("Unique transactions:")
print(unique_transactions)

print("\nDuplicate transactions:")
print(duplicates)