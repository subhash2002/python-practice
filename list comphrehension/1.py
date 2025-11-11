numbers=[1,2,3,4]
res='\n'.join([str(num)+' even' if num%2==0 else str(num)+' odd' for num in numbers])
print(res)

print()

prime='\n'.join([str(num)+' prime' for num in numbers if num>1 and num%2==0])
print(prime)

print()


prime='\n'.join([str(num)+' prime' if num%2==0 else str(num)+' not prime'  for num in numbers if num>1])
print(prime)

print('\n'.join([str(val)+'is even' for val in numbers if val%2==0]))

print({ind :'even'  if ind%2==0 else 'odd' for ind in [0,1,2,3,4] })
