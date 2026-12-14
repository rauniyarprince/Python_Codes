# with open("newtext.txt",'w') as f :
#   f.write("hello ")

# with open("newtext.txt","a") as f:
#   f.write("i am prince rauniyar" \
#   "deepak rauniyar")
li = [ "ia ma dfd","fdasdfasdfas","dfasdfasend"]
with open("newtext.txt","a") as f:
  f.writelines(li)
  data = f.read()
  print(data)
