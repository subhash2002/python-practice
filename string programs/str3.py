#common characters in a str
'''
str1='naina'
str2='reena'

clist=[]
for char1 in str1:
    for char2 in str2:
        if char1==char2 and char1 not in clist:
            clist=clist+[char1]

print(clist)

'''
#another mehod
'''
set1=set(str1)
set2=set(str2)

lst=set1 & set2
print(lst)
'''



#frequency of words in a sequence
'''
string="Sheena loves eating apples and mango . Her sister also loves eating apples and mango"

wordlist=list(set(string.split()))
print(wordlist)

for ele in wordlist:
    print(f'{ele}:{string.count(ele)}')
'''

#another method
'''
def freq_words():
    li=string.split()
    d={}
    for ele in li:
        if ele not in d.keys():
            d[ele]=0
        d[ele]=d[ele]+1
    print(d)
    
freq_words()
'''

#converstion list to dictionary
lst=[1,2]
lst2=[1,2,3]

print(dict(zip(lst,lst2)))

def dict_tuple():
    x={1: 1, 2: 2}
    for i in x.items():
        print(i)
dict_tuple()































