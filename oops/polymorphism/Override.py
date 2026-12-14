class animals:
  def bark(self):
    print("dog is barking")

class pet(animals):
  def bark(self):
    print("cat is barking")

p = pet()
a = animals()
p.bark()
a.bark()


