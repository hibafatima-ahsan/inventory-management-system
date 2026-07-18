import json

FILE_NAME = "inventory.json"


# ----------------------------
# Load Products
# ----------------------------
def load_products():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# ----------------------------
# Save Products
# ----------------------------
def save_products(products):
    with open(FILE_NAME, "w") as file:
        json.dump(products, file, indent=4)


# ----------------------------
# Add Product
# ----------------------------
def add_product():
    products = load_products()

    product_id = input("Enter Product ID: ")
    name = input("Enter Product Name: ")
    category = input("Enter Category: ")

    while True:
        try:
            quantity = int(input("Enter Quantity: "))
            price = float(input("Enter Price: "))
            break
        except ValueError:
            print("Invalid input! Try again.")

    product = {
        "id": product_id,
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price
    }

    products.append(product)
    save_products(products)

    print("\nProduct Added Successfully!\n")


# ----------------------------
# View Products
# ----------------------------
def view_products():
    products = load_products()

    if not products:
        print("\nNo Products Available.\n")
        return

    print("\n========== Product List ==========\n")

    for product in products:
        print(f"ID       : {product['id']}")
        print(f"Name     : {product['name']}")
        print(f"Category : {product['category']}")
        print(f"Quantity : {product['quantity']}")
        print(f"Price    : ${product['price']}")
        print("-" * 35)


# ----------------------------
# Search Product
# ----------------------------
def search_product():
    products = load_products()

    product_id = input("Enter Product ID: ")

    for product in products:
        if product["id"] == product_id:
            print("\nProduct Found\n")
            print(product)
            return

    print("Product Not Found")


# ----------------------------
# Update Stock
# ----------------------------
def update_stock():
    products = load_products()

    product_id = input("Enter Product ID: ")

    for product in products:
        if product["id"] == product_id:

            while True:
                try:
                    new_quantity = int(input("Enter New Quantity: "))
                    break
                except ValueError:
                    print("Invalid Quantity!")

            product["quantity"] = new_quantity

            save_products(products)

            print("Stock Updated Successfully!")
            return

    print("Product Not Found")


# ----------------------------
# Delete Product
# ----------------------------
def delete_product():
    products = load_products()

    product_id = input("Enter Product ID: ")

    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            save_products(products)

            print("Product Deleted Successfully!")
            return

    print("Product Not Found")


# ----------------------------
# Inventory Value
# ----------------------------
def inventory_value():
    products = load_products()

    total = 0

    for product in products:
        total += product["quantity"] * product["price"]

    print(f"\nTotal Inventory Value = ${total:.2f}")


# ----------------------------
# Low Stock Alert
# ----------------------------
def low_stock():
    products = load_products()

    print("\nLow Stock Products\n")

    found = False

    for product in products:
        if product["quantity"] < 5:
            print(product)
            found = True

    if not found:
        print("No Low Stock Products")
def update_price():
    products = load_products()

    if not products:
        print("\nNo Products Available.\n")
        return

    product_id = input("Enter Product ID to Update Price: ")

    for product in products:
        if product["id"] == product_id:

            print(f"\nCurrent Price: ${product['price']}")

            while True:
                try:
                    new_price = float(input("Enter New Price: $"))

                    if new_price <= 0:
                        print("Price must be greater than 0.")
                        continue

                    break

                except ValueError:
                    print("Invalid price! Please enter a number.")

            product["price"] = new_price

            save_products(products)

            print("\nPrice Updated Successfully!\n")
            return

    print("\nProduct Not Found!\n")

# ----------------------------
# Menu
# ----------------------------
def menu():

    while True:

        print("\n========== Inventory Management ==========")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Stock")
        print("5. Delete Product")
        print("6. Inventory Value")
        print("7. Low Stock Alert")
        print("8. Update Product Price")
        print("9. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            view_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            update_stock()

        elif choice == "5":
            delete_product()

        elif choice == "6":
            inventory_value()

        elif choice == "7":
            low_stock()

        elif choice == "8":
            update_price()

        elif choice == "9":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


menu()