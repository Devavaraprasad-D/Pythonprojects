
# Retail Billing System
    
def generate_bill():

    product_names = []
    prices = []
    quantities = []
    item_totals = []

    print("===================================")
    print("       WELCOME TO DEV SUPERMARKET")
    print("===================================")

    number_of_products = int(input("Enter number of products: "))

    # Enter product details
    for i in range(number_of_products):

        print("\nEnter details of Product", i + 1)

        name = input("Product name: ")
        price = float(input("Product price: "))
        quantity = int(input("Product quantity: "))

        # Validate price and quantity
        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity!")
            print("Please enter valid details.")
            continue

        total = price * quantity

        # Store product details
        product_names.append(name)
        prices.append(price)
        quantities.append(quantity)
        item_totals.append(total)

    # Calculate subtotal
    subtotal = sum(item_totals)

    # Apply discount
    if subtotal >= 5000:
        discount = subtotal * 0.10
    elif subtotal >= 2000:
        discount = subtotal * 0.05
    else:
        discount = 0

    # Calculate tax after discount
    amount_after_discount = subtotal - discount
    tax = amount_after_discount * 0.05

    # Calculate final bill
    final_amount = amount_after_discount + tax

    # Display final bill
    print("\n===================================")
    print("             FINAL BILL")
    print("===================================")

    print("Product Name\tPrice\tQuantity\tTotal")

    for i in range(len(product_names)):
        print(product_names[i], "\t",
              prices[i], "\t",
              quantities[i], "\t\t",
              item_totals[i])

    print("-----------------------------------")
    print("Subtotal:          Rs.", round(subtotal, 2))
    print("Discount:          Rs.", round(discount, 2))
    print("Tax (5%):           Rs.", round(tax, 2))
    print("-----------------------------------")
    print("Final Amount:      Rs.", round(final_amount, 2))
    print("===================================")
    print("       THANK YOU! VISIT AGAIN")
    print("===================================")


# Call the function
generate_bill()


