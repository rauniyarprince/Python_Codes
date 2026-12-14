from abc import ABC,abstractmethod

class Shape(ABC):
  @abstractmethod
  def area(self):
    pass

class Reactangle(Shape):
  def area(self):
    l = int(input("enter the length: "))
    b = int(input("etner the breadth: "))
    print("rectange area is:",l * b)

class Circle(Shape):
  def area(self):
    r = int(input("enter the radius : "))
    print("circle area is :", 3.14 * r * r)


c = Circle()
r = Reactangle()

c.area()
r.area()