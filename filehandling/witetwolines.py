f = open("new.txt",'w')
f.write("this is the first line\n")
f.write("this is the second line\n")
f.close()

f  = open("new.txt",'a')
f.write("this is the last line of the files")

f.close()

f = open("new.txt",'r')
data = f.read()
print(data)