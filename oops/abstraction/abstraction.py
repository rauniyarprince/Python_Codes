from abc import ABC,abstractmethod

class Vechile(ABC):
   @abstractmethod
   def start():
     pass

class bike(Vechile):
   def start(self):
      print("bike start with the button")

class car(Vechile):
   def start(self):
      print("car start with key")



c = car()
b = bike()

c.start()
b.start()