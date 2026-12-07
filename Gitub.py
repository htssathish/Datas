product = {}

def add_product():
    pname = input("Enter product name: ")
    price = int(input("Enter product price: "))
    qty = int(input("Enter product quantity: "))
    profit=int(input("Enter Profit Amount:"))

    amount = price * qty

    product[pname] = {
        "price": price,
        "quantity": qty,
        "amount": amount,
        "profit":profit
    }

    print("Product added successfully!")


def view_product():
    if len(product) == 0:
        print("No product available")
    else:
        total = 0

        for name, details in product.items():
            print("\nProduct Name:", name)
            print("Price:", details["price"])
            print("Quantity:", details["quantity"])
            print("Amount:", details["amount"])
            print("Profit:",details["profit"])

            total = total + details["amount"]

        print("\nTotal billable amount:", total)


add_product()
view_product()
