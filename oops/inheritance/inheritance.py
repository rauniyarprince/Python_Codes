class animals:
  def hungry(self):
    print("animals are hungry")

class dog(animals):
  def bark(self):
    print("dog is barking")

class cat(dog):
  def mewo(self):
    print("the cat is mewo")

c = cat()
c.hungry()
c.bark()
c.mewo()


