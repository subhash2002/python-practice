import pickle

d={'a':'hii','b':12}
with open('pic1.txt','wb') as fobj:
    content=pickle.dumps(d)
    fobj.write(content)
with open ('pic1.txt','rb') as fobj:
    val= pickle.load(fobj)
    print(val)
    with open('val.txt','w') as fobj:
        fobj.write(str(val))
    
