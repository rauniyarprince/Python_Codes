import re
text = "my name is prince rauniyar"
result = re.match("prince",text)

if result:
  print("pattern matched")
else:
  print("pattern not matched")


result2 = re.search("prince",text)

if result2:
  print("matched")
else:
  print("not matched")