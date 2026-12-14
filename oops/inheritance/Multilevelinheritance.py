class animals:
  def eat(self):
    print("the animals are eating")

class dog(animals):
  def bark(self):
    print("the dog is barking")

class puppy(dog):
  def weeping(self):
    print("puppy is weeeping")

p = puppy()
p.weeping()
p.bark()
p.eat()
