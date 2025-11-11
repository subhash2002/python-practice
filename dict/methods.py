d = {('a', 'b'): [1, 2]}
keys=list(d.keys())
values=list(d.values())
print(keys,values)


for i in range(len(keys)):
    newdict={keys[i]:values[i]}
    print(newdict)
             
d = {('a', 'b'): [1, 2], ('a', 'c'): [1, 2]}
d['m']=(6,)
new_dict={}
v=d.items()
print(v)
#result = [[keys, values] for keys, values in d.items()]
#print(result)

for keys, values in d.items():
    print(keys,values)
    for i in range(len(keys)):
        new_dict[keys[i]] = values[i]

print(new_dict)


print(len((6,)))