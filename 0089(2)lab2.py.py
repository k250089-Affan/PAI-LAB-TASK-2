products = {
    101: {
        "name": "Laptop",
        "category": "Electronics",
        "price": 60000,
        "quantity": 5
    },

    102: {
        "name": "Mouse",
        "category": "Electronics",
        "price": 4000,
        "quantity": 0
    },

    103: {
        "name": "Keyboard",
        "category": "Electronics",
        "price": 8000,
        "quantity": 10
    }
}


product_id = int(input("Enter product ID: "))

if product_id in products:
    print(products[product_id])
else:
    print("Product not found")


product_id = int(input("\nEnter product ID to update price: "))

if product_id in products:
    new_price = float(input("Enter new price: "))
    products[product_id]["price"] = new_price
    print("Price updated")
else:
    print("Product not found")


product_id = int(input("\nEnter product ID to update stock: "))

if product_id in products:
    new_quantity = int(input("Enter new quantity: "))
    products[product_id]["quantity"] = new_quantity
    print("Stock updated")
else:
    print("Product not found")


print("\nOut-of-stock products:")

for product_id in products:
    if products[product_id]["quantity"] == 0:
        print(products[product_id]["name"])