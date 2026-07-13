inventory = [
    {
        "name": "Laptop",
        "category": "Electronics",
        "price": 900,
        "quantity": 5
    },
    {
        "name": "Mouse",
        "category": "Accessories",
        "price": 25,
        "quantity": 20
    }
]

def add_product():
    print("Enter product name: ", end="")
    name = input()
    print("Enter the Product Category: ", end='')
    category = input()
    print("Enter the price: ", end="")
    price = int(input())
    print("Enter quantity: ", end='')
    quantity = int(input())
    
    product = {}
    
    product["name"] = name
    product["category"] = category
    product["price"] = price
    product["quantity"] = quantity
    
    inventory.append(product)

def view_products():
    print("-" * 65)
    print(f"{'No.':<5}{'Product Name':<20}{'Category':<15}{'Price':<10}{'Quantity'}")
    print("-" * 65)

    for index, product in enumerate(inventory, start=1):
        print(
            f"{index:<5}"
            f"{product['name']:<20}"
            f"{product['category']:<15}"
            f"{product['price']:<10}"
            f"{product['quantity']}"
        )

    print("-" * 65)

view_products()
    
