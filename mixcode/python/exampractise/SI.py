# p = float(input("enter the principle: "))
# r = float(input("enter the annual rate: "))
# t = float(input("enter the time of year: "))

# S_I = (p*r*t)/100
# print(S_I)

s = input("Enter a string: ")
print("Length:", len(s))
print("Reverse:", s[::-1])
vowels = "aeiouAEIOU"
count = 0
for ch in s:
    if vowels in ch:
        count += 1
print("Vowel count:", count)
