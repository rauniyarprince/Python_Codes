li = [8,9,6.3,9,89,3]
operation = list(map(lambda x: x*2,li))
print(operation)

# by default function
def cube(a):
  return a*a*a

li = [2,9,6.9,8,2,3]
result = list(map(cube,li))
print(result)


