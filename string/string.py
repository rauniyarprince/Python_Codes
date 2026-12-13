# str = "princerauniyar"
# str2 = "PRANSHU VERMA"


# #concatentaion
# str3 = str+str2
# print(str3)

# #indexing
# print(str[0])
# print(str2[-1])

# #slicing
# print(str[::-1])
# print(str3[-1::])
# print(str[1:5:2])

# #iterable
# for char in str:
#   print(char)

# #repeating
# str_repeat = str*3
# print(str_repeat)

# #membership
# print("ri" in str)

# #coparison
# print("hello" == "hello")

# #caseconversion
# print(str.capitalize())
# print(str.upper())
# print(str.lower())
# print(str.replace("in","jag"))


name = input("enter the name: ")
vowel = "aeiou"
value = 0
const = 0
for i in name:
  if i in vowel:
    value +=1
  else:
    const +=1

print("vowel is :",value)
print("const is:",const)
