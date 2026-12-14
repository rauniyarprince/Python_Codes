class Bank:
  def __init__(self,balance):
    self.__balance = balance


  def deposit(self,amount):
    self.__balance +=amount
    print("deposited: ",amount)

  def show_balance(self):
    print("total balance:",self.__balance)

b = Bank(5000)

b.deposit(2000)
b.show_balance()