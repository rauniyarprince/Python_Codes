class student:
  def details(self,name,marks):
   self.__name = name
   self.__marks = marks

  def show(self):
    print("student name = ",self.__name,", student mark = ",self.__marks)

s = student()
s.details("prince",35)
s.show()
print(s.__name) 
# can not be accessed direct becuse it is private behaviour 


