n = int(input("enter the number "))
if n%2==0 and n%3==0:
  print("the no is divisible by both 2&3")
elif n%2== 0:
  print("the number is divisible only 2")
elif n%3==0:
  print("the no is divisible onlt 3")
else:
  print("not divisible")