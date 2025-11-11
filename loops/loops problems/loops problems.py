'''
num=2025
s=str(num)
if len(s)%2==0:
     a=int(s[:len(s)//2])
     b=int(s[len(s)//2:])
     c=(a+b)**2
     if num==c :
         print('tech number')
     else:
         print('not a tech number')
   
else:
     print('not a tech number')



num=2025
res=0
dup=num
while num >0:
   rem=num%1000
   print(rem)
   res=res+rem
   num=num//100
sqt=res**2
print(sqt)
if dup==sqt:
    print('tech number')
else:
    print('note a tech number')



num=7
while num >0:
     print (num)
     num=num-1
else:
     print(0)
'''
      

'''
num=11
fcount=0
for i in range(2,num//2):
     if num%i==0:
          fcount+=1
if fcount>=1:
     print('not a prime')
else:
     print('prime')


num=2
fcount=0
for  i in range(1,num):
      if num%i==0:
           fcount+=1
           if fcount>1:
                print('not a prime number')
                break         
else:
     print('prime')

num=2
if num>1:
       for  i in range(2,num//2):
            if num%i==0:
                  print('not a prime number')
                  break 
           
       else:
              print('prime')
else:
     print('not a prime')
     
num = 29  # You can change this value to test different numbers

if num > 1:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("not a prime number")
            break
    else:
        print("prime")
else:
    print("not a prime number")
         
'''          

    
     
     
'''
num=5
fact=1
for i in range(1,num+1):
     fact=fact*i

print(fact)


num=12
fcount=0
if num>3:
     for i  in range(2,num+1):
          if num%i==0:
               fcount+=1
     print(f'fcount is {fcount}')
     if fcount>2:
           print('composite numbers')
     else:
          print('not a composite')
else:
     print('not a composite')

num=7
if num>3:
     for i in range (2,num//2):
          if num%i==0:
               print('composite number')
               break
     else:
          print('not a composite number')
else:
     print('not a composite number')
'''


'''
num=12345
count=0

while num>0:
     num=num//10
     count+=1
print(count)
     
     
num=12345
count=0
if  num==0:
      count=1
    
else:
     for i in range(len(str(num))):
          if num==0:
               break
          count=count+1
          num=num//10
                  
print(count)

'''
'''
num=153
power=len(str(num))
dup=num
res=0
while num>0:
     rem=num%10
     res=res+rem**power
     num=num//10
print(res)


if dup==res:
     print('armstrong number')
else:
     print('not a armstrong number')

'''
'''

num=19
if num<10:
      if num==1 or num==7:
           print('Happy number')
      else:
           print('not a happy nymber')


while num>9:
     res=0
     while num>0:
          rem=num//10
          res=res+rem**2
          num=num//10
     num=res
     if res<10:
          if res==1 or res==7:
               print('happy number')
          else:
               print('not a happy nymber')




num=19
while num>9:
     res=0
     while num>0:
          rem=num//10
          res=res+rem**2
          num=num//10
     num=res
if num==1 or num==7:
     print('happy')
else :
     print('not happy')
     
     
'''


def rev(num,res=0):
     while num>0:
          rem=num%10
          res=res*10+rem
          num=num//10
     return res
def prime(num):
     for val in range(2,num//2+1):
          if num%2==0:
               return False
     return True
def emrip(num):
     var=rev(num)
     if var!=num and prime(num) and prime(var):
          return 'emrip number'
     return 'not an emrip number'
print(emrip(13))
     



























  







































     
