class operation:
  def __init__(self,value1,value2):
    self.__value1=value1
    self.__value2=value2

  def sum(self):
    result = self.__value1+self.__value2
    print(result)

o = operation(25,20)
o.sum()
