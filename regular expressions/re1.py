import re

s='sathya ia a mf'

print(re.findall('a',s))

s='a ab abbc abbbbc abbc c'
print(re.findall('a?',s))