from abc import ABC, abstractmethod

# Abstract class
class PaymentProcessor(ABC):
    @abstractmethod
    def authenticate(self):
        pass

    @abstractmethod
    def make_payment(self, amount):
        pass
#     def hello(self):
#         print('hello')
# PaymentProcessor.hello()

# Concrete class 1
class CreditCardPayment(PaymentProcessor):
    def authenticate(self):
        print("Authenticating Credit Card...")

    def make_payment(self, amount):
        print(f"Processing credit card payment of {amount}.")

# Concrete class 2
class UpiPayment(PaymentProcessor):
    def authenticate(self):
        print("Authenticating UPI ID...")

    def make_payment(self, amount):
        print(f"Processing UPI payment of {amount}.")

# Concrete class 3
class PayPalPayment(PaymentProcessor):
    def authenticate(self):
        print("Authenticating PayPal account...")

    def make_payment(self, amount):
        print(f"Processing PayPal payment of {amount}.")

# Client Code
def process_payment(payment_method, amount):
    payment_method.authenticate()
    payment_method.make_payment(amount)

# Example Usage
credit_card = CreditCardPayment()
upi = UpiPayment()
paypal = PayPalPayment()

print("---- Credit Card Payment ----")
process_payment(credit_card, 1000)

print("\n---- UPI Payment ----")
process_payment(upi, 500)

print("\n---- PayPal Payment ----")
process_payment(paypal, 2000)




class mass(ABC):
    @abstractmethod
    def bruh(self):
        pass
    
class massed(mass):
    def bruh(self):
        print('abstract class')
        return super().bruh()
    
    def bros(self):
        print('not abstract')
        
obj1=massed()
obj1.bros()
#massed.bruh()
print(obj1.bruh())

