class Bank:
  def __init__(self,balance):
    self.__balance = balance
    print("previous amount: ",balance)

  def deposite(self,amount):
    self.__balance += amount
    print("deposite amount:",amount)

  def show_balance(self):
    print("total balance :",self.__balance)


b = Bank(5000)
b.deposite(2000)
b.show_balance()
