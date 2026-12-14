class animal:
  def hungry(self):
    print("animals are hungry")

class Dog(animal):
  def bark(self):
    print("the dog is barking")

d = Dog()
d.bark()