class wrapper:
  def __init__(self,value):
    self.__value = value
    

  def updatevalue(self,update):
    self.__value = update

  def showvalue(self):
    print("value is:",self.__value)


w = wrapper(50)
w.showvalue()
w.updatevalue(200)
w.showvalue()

