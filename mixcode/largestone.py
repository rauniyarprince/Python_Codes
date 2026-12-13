n = int(input("enter the number for input "))
li = []
for i in range(1,n+1):
  n = int(input("enter the number "))
  li.append(n)

max = li[0]

for i in li:
  if i>max:
    max = i

print("greatest is :",max )
