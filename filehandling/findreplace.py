import re
with open("reddata.txt",'w') as f :
  li = [ "python is the best powerful oops language\n","its is very robust language\n","i loves the python"]
  f.writelines(li)
  f.close()

with open("reddata.txt",'r') as f:
  data = f.read()
  f.close()

  
  readupdate = re.sub("python","java",data)

  with open("readdata",'w') as f:
    f.write(readupdate)

    f.close()

    print("word update succesfuly")
    print(readupdate)

