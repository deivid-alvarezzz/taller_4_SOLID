
class Discount:
    def __init__(self, items):
        self.items = items
        self.total=sum(self.items)

    def calculate_total(self):
        return self.discount(self.total)
class RegularDiscount(Discount):
    def discount(self,total):
        return total*0.9*1.19
class VipDiscount(Discount):
    def discount(self,total):
        return total*0.8*1.19
class EmployeeDiscount(Discount):
    def discount(self,total):
        return total*0.5*1.19
        
class Payment:
    def pagar(self):
        print ("procesando pago...")

class Card(Payment):
    def pay(self):
        super().pagar()
        print("pago realizado con tarjeta")
class Cash(Payment):
    def pay(self):
        super().pagar()
        print("pago realizado en efectivo")
class Bank(Payment):
    def pay(self):
        super().pagar()
        print("pago realizado con transferencia bancaria")
class SaveOrder:
    def save(self, order_id):
        print(f"Guardando pedido {order_id} en MySQL...")

class Report:       
    def __init__(self, discount):
        self.discount = discount

    def generate_report(self):
        total = self.discount.calculate_total()
        print(total)

discount = EmployeeDiscount([10,20,30])
payment = Cash()
payment.pay()
report = Report(discount)
report.generate_report()