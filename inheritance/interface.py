from abc import ABC, abstractmethod 

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class ReceptGenerator(ABC):
    @abstractmethod
    def generate_receipt(self,amount):
        pass

class CreditPayment(Payment,ReceptGenerator):
    def __init__(self,credit_no):
        self.credit_no=credit_no

    def pay(self, amount):
        last4=self.credit_no[-4:]
        print(f"Paid {amount} using credit card XXXXXXXXXXX{last4}")
    
    def generate_receipt(self, amount):
        return f"Receipt: Paid {amount} via credit card"

p = CreditPayment("1234567812345678")

p.pay(5000)
print(p.generate_receipt(5000))

