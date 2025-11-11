'''
class A:
    def prime(self,a):
        if a<2 and a%2==0 :
            return f'{a} not a prime'
        return f'{a} is a prime'
class B(A):
    def check(self,l):
        for i in l:
           print( A.prime(self,i))
obj=B()

obj.check([3,4,6])
'''

class bank():
    
    def __init__(self,name,mobno,accno,accbal,pin):
        self.name=name,
        self.mobno=mobno,
        self.accno=accno,
        self.accbal=accbal
        self.pin=pin
        print('what do you want to do? \nwithdraw \ndeposit')
        operation=input('enter withdraw or deposit or check balance :')
        if operation=='deposit':
            self.deposit()
        elif operation=='withdraw':
            self.withdraw()
        elif operation=='check balance':
            self.checkbal()
        else:
            print('enter valid opeartion')
            return
    @staticmethod
    def checkpin():
         pinno=int(input('enter the pin :'))
         return pinno
    def deposit(self):
        if self.pin==self.checkpin():
            amt=int(input('enter the amount :'))
            if 0<amt<=20000:
                self.accbal+=amt
                print(f'avilable amount {self.accbal}')
            else:
                print(' enter valid amount')
        else:
            print('enter correct pin')
    def withdraw(self):
        if self.pin==self.checkpin():
            amt=int(input('enter the amount to withdraw :'))
            if 0<amt<=20000:
                if amt<=self.accbal:
                      print(f'success fully withdrawed {amt}')
                      self.accbal-=amt
                      print(f'remaining balaance is {self.accbal}')
                else:
                    print('balance not available')
            else:
                print('enter valid amount')
        else:
            print('enter correct pin')
    def checkbal(self):
        if self.pin==self.checkpin():
            print(f'available balance: {self.accbal}')
                      
        else:
            print('enter correct pin')
        
cust1=bank('subhash',2344555,3345567,2000,1233)

        
