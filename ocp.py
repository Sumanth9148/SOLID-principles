from abc import ABC, abstractmethod

# 🔹 Abstraction
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass


# 🔹 Inheritance
class CardPayment(Payment):
    def pay(self):
        return "Paid using Card"


class UPIPayment(Payment):
    def pay(self):
        return "Paid using UPI"


payments = [CardPayment(), UPIPayment()]

for p in payments:
    print(p.pay())
