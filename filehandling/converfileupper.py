with open("new.txt",'r') as f:
  data = f.read()
  print("data is read")

  f.close()

  upper = data.upper()

with open("copytext.txt",'w') as f:
  f.write(upper)
  print("content is converted into upper case")
  f.close()

  with open("copytext.txt",'r') as f:
    data = f.read()
    print("all copy content: ",data)