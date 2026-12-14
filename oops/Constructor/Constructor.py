class student:
  def __init__(self,name,age,course):
    self.name = name
    self.age = age
    self.course = course

  def show(self):
    print("student name:",self.name)
    print("student age:",self.age)
    print("student course:", self.course)


s = student("prince",20,"python")
s.show()