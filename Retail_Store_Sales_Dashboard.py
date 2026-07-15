customer_name=input("Enter Customer Name:  ")
customer_age=int(input("Enter Customer Age:  "))
product_name=input("Enter Product Name:  ")
quantity=int(input("Enter Product Quantity:  "))
price=float(input("Enter Product Price:  "))
membership=input("Enter Membership (yes/no):  ").lower()
payment=input("Enter Payment Method (card/upi/cash):  ").lower()

print(type(customer_name))
print(type(product_name))
print(type(quantity))
print(type(price))
print(type(membership))
print(type(payment))

quantity_float=float(quantity)
price_int=int(price)
age_string=str(customer_age)
price_string=str(price)

print("\n--- Data Type Coversion ---")
print("Quantity as Float:", quantity_float)
print("Price as Integer:", price_int)
print("Age as String:", age_string)
print("Price as String:",price_string)



total_price = quantity*price

def calculate_discount(total, member):
    if member=="yes":
        return total*0.1
    else:
        return total*0.05
    
def calculate_gst(amount):
    return amount*0.18

def sales_insight(final_amount):
    if final_amount>=8000:
        return "High Value Sale"
    elif final_amount>=3000:
        return "Medium Value Sale"
    else:
        return "Low Value Sale"
    
discount = calculate_discount(total_price, membership)
gst = calculate_gst(total_price-discount)
final_bill = total_price-discount+gst

if final_bill>=10000:
    category= "Diamond Customer"
elif final_bill>=5000:
    category="Gold Customer"
elif final_bill>=2000:
    category = "Silver Customer"
else:
    category="Regular Customer"

if membership=="yes":
    if final_bill>5000:
        reward ="Free Gift Voucher"
    else:
        reward ="100 Reward Point"
else:
    if final_bill>5000:
        reward ="Invite for Membership"
    else:
        reward = "No Rewards"

if payment == "upi":
    payment_status = "Instant Payment"
elif payment == "card":
    payment_status = "Card Verified"
elif payment == "cash":
    payment_status = "Cash Received"
else:
    payment_status = "Invalid Payment Method"



print("\n======= Smrt Sales Report =======")
print("Customer Name: ", customer_name)
print("Customer Age: ", customer_age)
print("Product Name: ", product_name)
print("Quantity: ", quantity)
print("Price per Item: ", price)
print("Total Price =", total_price)
print("Discount =", discount)
print("GST =", gst)
print("Grand Total =", final_bill)
print("Customer Category =", category)
print("Customer Reward =", reward)
print("Payment Status =", payment_status)