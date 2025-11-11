mani={'frn1':'ram','frn2':'raj','frn3':'guna'}
ram={'frn1':'kumar','frn2':'kishore'}
mughil={'frn1':'praveen','frn2':'naveen','frn3':'ramesh'}

oldfr={'frnd1':'mani','frnd2':'ram','frnd3':'mughil'}

friends={'mani':mani,'ram':ram,'mughil':mughil}
print(friends)

newfr=[]
for ele in friends.values():
    print(ele)
    for eles in ele.values():
        if eles not in newfr and eles not in oldfr.values():
            newfr+=[eles]

print(newfr)


