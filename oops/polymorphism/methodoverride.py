class Bank:
  def interest(self):
    print("Bank interest is 5%")

class HDFC(Bank):
  def interest(self):
    print("HDFC interest rate is 6%")

class SBI(Bank):
  def interest(self):
   print("SBI interest rate is 7%")

class ICICI(Bank):
  def interest(self):
    print("ICICI interest rate is 8%")

B = Bank()
I = ICICI()
S = SBI()
H = HDFC()

B.interest()
I.interest()
S.interest()
H.interest()

  