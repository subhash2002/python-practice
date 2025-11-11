
import re

def r1():
    s='a*sc^cd#cA1X3D5%7)'
    print(re.match('g',s))
    print(re.search('1',s))
    print(re.sub('c','',s,1))
    print(re.subn('c','',s))
    print(list(re.finditer('c',s)))

    obj=re.compile('c')
    print(obj.sub('',s))
    a='adcvffvb'
    #print(re.match('c',a).group())
    print(re.search('c',a).group())
    print(re.search('v.+',a))
    print(re.findall('v|f',a))
    print(re.search('v|f',a))



def s2():
    s='ab*-!'
    s2='ascf=+dfg'
    s3=r'@#1\b@$'
    print(re.search('\w\w\w',s2))
    print(re.search('\w\w\w',s))
    print(re.search('\w\w\W',s))
    print(re.findall('\w\w\w',s2))
    print(re.findall(r'\\b\W\W',s3))
    print(re.search('\w{0,}\W{1,}\w',s2))
s2()



    
