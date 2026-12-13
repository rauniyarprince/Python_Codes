age = int(input("enter the age: "))
if age<=0:
  print("invalid age")
elif age<=12:
  print("child")
elif age<=19:
  print("teeneger")
else:
  print("adult")