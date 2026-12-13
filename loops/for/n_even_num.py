n = int(input("enter the n number: "))
li = []
for i in range(1,n+1):
  if i%2==0:
    li.append(i)

print("even no is: ",li)
