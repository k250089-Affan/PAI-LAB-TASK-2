products = { 101: {
        "name": "Rusk",
        "quantity": 20,
        "price": 200},
        102: {
        "name": "Biscuit",
        "quantity": 50,
        "price": 100},
        103: {
        "name": "Jelly",
        "quantity": 30,
        "price": 250},
        104: {
        "name": "Yogurt",
        "quantity": 10,
        "price": 150
        }
        }

cart = {}

def add_to_cart(product_id, quantity):
    if product_id in products:
        if products[product_id]["quantity"] >= quantity:
            cart[product_id] = quantity
        else:
            print("Not enough stock available.")
    else:
        print("Product not found.")

def remove_from_cart(product_id):
    if product_id in cart:
        del cart[product_id]
    else:
        print("Product not in cart.")

def modify_cart(product_id, quantity):
    if product_id in cart:
        if products[product_id]["quantity"] >= quantity:
            cart[product_id] = quantity
        else:
            print("Not enough stock available.")
    else:
        print("Product not in cart.")

def calculate_total():
    total = 0
    for product_id, quantity in cart.items():
        total += products[product_id]["price"] * quantity
    return total

while True:
    print("\n1. Add to cart")
    print("2. Remove from cart")
    print("3. Modify cart")
    print("4. View cart")
    print("5. Checkout")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        product_id = int(input("Enter product ID to add: "))
        quantity = int(input("Enter quantity: "))
        add_to_cart(product_id, quantity)
    elif choice == 2:
        product_id = int(input("Enter product ID to remove: "))
        remove_from_cart(product_id)
    elif choice == 3:
        product_id = int(input("Enter product ID to modify: "))
        quantity = int(input("Enter new quantity: "))
        modify_cart(product_id, quantity)
    elif choice == 4:
        print("\nCart contents:")
        for product_id, quantity in cart.items():
            print(products[product_id]["name"], "x", quantity)
    elif choice == 5:
        total = calculate_total()
        print("\nTotal amount:", total)
        break
    elif choice == 6:
        break
    else:
        print("Invalid choice.")