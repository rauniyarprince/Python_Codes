class Calculator:
  def add (self,a,b=0,c=0):
    print(a+ b+ c)

c = Calculator()
c.add(10)
c.add(20,80,10)
c.add(85,20)