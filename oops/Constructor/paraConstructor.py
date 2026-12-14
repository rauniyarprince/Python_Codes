class parent:
  def __init__(self,name,mark):
    self.name = name
    self.mark = mark
    print("it is a defalut constrctor")
    pass 

  def add(self,a,b):
    print(a+b)

  def show(self):
    print(self.name,self.mark)


p =parent("prince",25)
p.add(5,4)
p.show()