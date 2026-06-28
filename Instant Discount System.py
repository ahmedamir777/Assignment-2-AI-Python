print(f"Welcome to the Discount Calculator ;)")
payment = int(input("Enter the required payment : "))
discount = 0
if payment<100:
    payment -=(discount/100)*payment
elif payment >=500:
    discount +=30
    payment -=(discount/100)*payment
else:
    discount +=10
    payment -=(discount/100)*payment
print(f"The available discount for you is {discount}% and the required payment after discount is {payment}")    

