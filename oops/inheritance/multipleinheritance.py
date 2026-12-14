class father:
  def skill(self):
    print("father driving the car")

class mother:
  def work(self):
    print("mother cooked the food")

class child(father,mother):
  def read(self):
    print("the child learn the python")

c =child()
c.read()
c.work()
c.skill()
  