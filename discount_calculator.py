def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# prompt the user for input
original_price = float(input("Enter the original price: "))
discount = float(input("Enter the discount percentage: "))
final_price = calculate_discount(original_price, discount)

if discount_percent >= 20:
    print(f"The final price after a {discount}% discount is: ${final_price:.2f}")
    else:
    print(f"The final price is: ${final_price:.2f}")

