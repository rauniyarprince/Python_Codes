year = int(input("enter the year: "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 !=0):
  print("its a leap year") #2000,2024,2028
else:
  print("not leap year") #2023,2026