def outer(args):
    def inner():
        obj=args()
        return obj
    return inner

@outer
class Sunday():
    def __init__(self):
        print('attend on any day')
        
    def M1(self):
        print('M1 is executing')

Sunday().M1()     

class A:
    def method(self):
        print("Method in class A")

class B(A):
    def method(self):
        print("Method in class B")

class C(A):
    def method(self):
        print("Method in class C")

class D(C,B):
    def method(self):
        print("Method in class D")

class E(C, B):
    pass

class F(D, E):
    pass

# Create an object of class F
obj = F()
obj.method()

print(F.mro())