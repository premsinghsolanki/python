#Receipt & Normalization Mini-Script: Write a small script that takes item_name, unit_price (float), quantity (int), and is_member ("true"/"false" normalized safely to bool). Compute the subtotal, apply a 10% discount if is_member is True, and print a clean summary with sep/end.

itemName = input("Enter the item name:").strip()
# print ("You have entered", itemName)
unitPrice = input ("Enter the price of the item:").strip()
price = float(unitPrice)
rawQuantity = int(input("Enter the quantity:")) # If typecasting the input in the same line then don't use .strip() otherwise it will raise the attribute error.
# quantity = int(rawQuantity)
member = input("Are you a member! True or False:").strip().lower()
isMember = member == "true"
subTotal = (price * rawQuantity ) 
discount = subTotal * 0.10 if isMember else 0.0
total = subTotal - discount
print ("Item",itemName, "Price", price, "Quantity", rawQuantity, sep = " : " , end = " --> ")
print(f"Total: {total:.2f}")