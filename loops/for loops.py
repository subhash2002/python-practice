
'''
l=[('a','b',5),(6,7,8)]
for e1,e2,e3 in l:
   for value in e1,e2,e3:
       print(value)
l=[('a','b',5),(6,7,8)]
for listvalues in l:
   for value in listvalues:
       print(value)
'''
'''
d={'a':1,'b':2,'c':(23,43,'a')}
for val in d:
    print(val)

print(d.items())   
    
for i in d.items():
    for j in i:
        print(j)

for i in d:
    print(f'{i}:{d[i]}')

'''

l=[(9,3,4),(1,2,3)]
for i in l:
    for j in i:
        print(j)
        
l = [('a', 'b', 5), (6, 7)]

for item in l:
    for element in item:
        print(element, end=' ')

    print()     
    
'''
Outer Loop (for item in l)  ──► [ ('a', 'b', 5) ]   ─────► [ ('6', '7') ]
                           │
                           │
                           │
                           │
  Inner Loop (for element in item)
    ├─────────────────────────────────────────────────────────────┐
    │                                                             │
    │   1st Iteration (Tuple: ('a', 'b', 5))                      │
    │                                                             │
    │     ┌─────────────┬─────────────────┬─────────────┐         │
    │     │ Print 'a'   │ Print 'b'       │ Print '5'   │         │
    │     │ (space)     │ (space)         │ (space)     │         │
    │     └─────────────┴─────────────────┴─────────────┘         │
    │     │                                                  New  │
    │     └────► End of inner loop. Executes standalone print().  │
    │                                                             │
    │   Prints a newline (separating each tuple output)           │
    │                                                             │
    │──────────────────────────────────────────────────────────────│
    │                                                             │
    │   2nd Iteration (Tuple: (6, 7))                             │
    │                                                             │
    │     ┌─────────────┬─────────────┐                           │
    │     │ Print '6'   │ Print '7'   │                           │
    │     │ (space)     │ (space)     │                           │
    │     └─────────────┴─────────────┘                           │
    │     │                                                  New  │
    │     └────► End of inner loop. Executes standalone print().  │
    │                                                             │
    │   Prints a newline (separating each tuple output)           │
    │──────────────────────────────────────────────────────────────│
'''
