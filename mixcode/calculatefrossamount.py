quantity = int (input("enter the quantity: "))
price = float(input("enter the price: "))
grossamount = float(quantity * price) 
print("gross amount is : ", grossamount)

if grossamount >= 999 :
  discount = grossamount * 10/ 100 
else:
  discount = 0

amountpayble = grossamount - discount

print("grossamount :", grossamount)
print("discount: ",discount)
print("amountpayble :" ,amountpayble)