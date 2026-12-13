quantity = float(input("enter the quantity: "))
price =  float(input("enter the price: "))
gross_amount = quantity*price
if gross_amount>=2000:
  discount = gross_amount*0.10
else:
  discount = 0
total_amount = gross_amount - discount
print("totalamount : ",total_amount)
print("discount", discount)



