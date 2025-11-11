import json
d={'a':[1,2,3,4],'b':['subhash',21]}
# with open('m1.json','w') as fobj:
#     content=json.dumps(d ,indent=5)
#     fobj.write(content)
# with open('m1.txt','w') as fobj:
#     json.dump(d,fobj,indent=3)
    
with open('m1.json','r') as fobj:
    # con=fobj.read()
    pyth=json.load(fobj)
    print(pyth)
    print(type(pyth))
    with open('pyth.py','w') as fobj:
        fobj.write(str(pyth))
    

    