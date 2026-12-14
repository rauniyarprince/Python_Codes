class company:
  def job(self):
    print("company provides job")


class employee(company):
  def work(self):
    print("the employee work on this company")
    

class developer(company):
  def code(self):
    print("developer build the project")




c = developer()
c.code()
c.job()



e = employee()
e.work()
e.job()
