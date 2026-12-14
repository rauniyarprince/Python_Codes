class student:
  def __init__(self,amount):
    self.bankname = "HDFC"
    self.__amount = amount

  def deposite(self,deposit):
    self.__amount += deposit

  def showbalance(self):
    print("your total amount is:",self.__amount)


s= student(2000)
s.showbalance()

s.deposite(1000)
s.showbalance()
print(s.bankname)
# print(s.__amount)