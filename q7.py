#Question 7

# Write a complete program that does all of the following: 
# a) Create a list of at least 6 product dictionaries, each with: name, price, category, quantity 
# b) Write a generator function low_stock(products, threshold=5) that yields products where quantity < threshold 
# c) Write a generator function expensive_items(products, min_price=1000) that yields products above the given price 
# d) Use list comprehension to create a list of product names in UPPERCASE for a given category 
# e) Use map() and lambda to apply a 10% price increase to all products 
# f) Use filter() and lambda to show only products with quantity > 0 (in-stock items) 
# g) Write a function search_product(name, **kwargs) that searches by name and accepts optional filters (category, max_price) as keyword arguments. Raise a custom exception ProductNotFoundError if no match is found. 
# h) Save the final updated inventory to 'inventory.json'. Read it back using read() and print total character count of the file. 
     

import json

# Custom Exception
class ProductNotFoundError(Exception):
    pass

# a)
products = [
    {"name": "Laptop", "price": 55000, "category": "Electronics", "quantity": 3},
    {"name": "Phone", "price": 25000, "category": "Electronics", "quantity": 10},
    {"name": "Chair", "price": 3000, "category": "Furniture", "quantity": 7},
    {"name": "Table", "price": 8000, "category": "Furniture", "quantity": 2},
    {"name": "Headphones", "price": 1500, "category": "Accessories", "quantity": 0},
    {"name": "Keyboard", "price": 1200, "category": "Accessories", "quantity": 6}
]


# b)
def low_stock(products, threshold=5):
    for product in products:
        if product["quantity"] < threshold:
            yield product


# c)
def expensive_items(products, min_price=1000):
    for product in products:
        if product["price"] > min_price:
            yield product


# d)
category = "Electronics"

uppercase_names = [product["name"].upper() for product in products if product["category"] == category]

print("Uppercase names:", uppercase_names)


# e)
updated_products = list(
    map(lambda p: {**p, "price": p["price"] * 1.10}, products)
)

print("\nUpdated prices:")
for p in updated_products:
    print(p)


# f)
in_stock = list(
    filter(lambda p: p["quantity"] > 0, updated_products)
)

print("\nIn-stock products:")
print(in_stock)

# h)
with open("inventory.json", "w") as file:
    json.dump(updated_products, file, indent=4)

with open("inventory.json", "r") as file:
    data = file.read()

print("\nTotal characters in inventory.json:", len(data))