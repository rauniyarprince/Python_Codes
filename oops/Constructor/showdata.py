class student:
  def __init__(self,name,age,marks):
   self.name = name
   self.age = age
   self.marks = marks

  def show(self):
    print("name",self.name)
    print("age",self.name)
    print("marks",self.marks)

s = student("prince",25,85)
s.show()


