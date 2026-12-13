def factorial(n):
  fact = 1
  for r in range(1,n+1):
    fact *= r
  return fact

result = factorial(5)
print(result)