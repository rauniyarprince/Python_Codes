#create a dictionary in two way
#we can create using a curly braces
dic = {"prince":96,"deepak":89,"pranshu":63,"kartik":95,"shivam":75}

#we can create the dictinary using dict function

dict2 = dict([
  ("prince",96),
  ("deepak",89),
  ("pranshu",63),
  ("kartik",95),
  ("shivam",75)
   ])
print(dict2)


#aceesting the dictionary in different ways

#by using the key function we can access the all key in the dictionary 
for key in dict2.keys():
  print(key)

#by help of values() function we can retrive the all values in the dictionay 
for value in dict2.values():
  print(value)

#items
for key,value in dict2.items():
  print(key,value)

print(dict2["prince"])
dict2["prince"] = 63
print(dict2["prince"])

dict2["ananya"] = 85
print(dict2)

del dict2["ananya"]
print(dict2)

print(dict2.get("princee"))


#function use
dict2.update({"age":25})
print(dict2)

delete = dict2.pop("age")
print(delete)

del dict2["pranshu"]
