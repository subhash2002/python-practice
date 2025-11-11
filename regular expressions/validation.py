import re
def numbervalidation():
    number=input("enter 10 digit number:")[:10]
    print(number)
    s=f'+91-{number}'
    print(re.match('[+]91(-| )[6789][0-9]{9}$',s))


def emailvlaidation():
    email=input('enter your email:')
    if re.match ('^[a-zA-Z]+([0-9]|'')+@gmail.com$',email):
        print('valid email')
    else:
        print('invalid email')

def ipvalidation1():
    ip=input('enter ip address:')
    if re.match('^[0-255]+[.]{1}+[0-255]+[.]{1}+[0-255]+[.]{1}+[0-255]',ip):
        print('vaild ip')
    else:
        print('invalid ip address')
ipvalidation1()

def validationip2():
    ip=input('enter ip address:')
    if re.match('^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])[.]){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$',ip):
        print('vaild ip')
    else:
        print('invalid ip address')


#value=input('enter a value:')
#print(re.match('^[a-z]{3}',value))


