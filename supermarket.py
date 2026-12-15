print("Welcome to SBS Supermarket")

customer_name = input("Enter your name: ")
different_products = int(input("How many different products do you want to purchase: "))

products = [] # ["meta glasses", "mobile phone"]
prices = [] # [1000000, "100000000", 202020200]
qtys = [] # [3,4]

for i in range(different_products):
    product_name = input("Enter the product name: ")
    products.append(product_name)
    product_price = float(input("Enter the product price: "))
    prices.append(product_price)
    product_qty = int(input("Enter the product quantity: "))
    qtys.append(product_qty)


cost_products = [] # [3000000,]
for i in range(len(prices)):
    cost_products.append((prices[i] * qtys[i]))


total_amount = sum(cost_products)


if total_amount > 50000:
    total_amount -= 5/100 * total_amount
else:
    pass

payment = float(input(f"Enter your payment N{total_amount}: "))

while payment < total_amount:
    payment = float(input(f"Wrong amount,  you're to pay exactly N{total_amount}: "))


print("Thanks for Patronizing")
print(f"Customer's name: {customer_name}")
print(f"Total Amount: N{total_amount}")
print(f"Discount Received: {"5% Discount" if total_amount > 50000 else "No Discount"}",)
print(f"Final Bill (tax added): N{total_amount + 200}")
print(f"Amount Paid: N{payment}")
print(f"Change Received: N{(payment - total_amount) if payment > total_amount else 0.00}")




