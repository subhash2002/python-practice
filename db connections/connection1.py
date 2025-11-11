import sqlite3
connobj=sqlite3.connect('subhash')
print(connobj)
curobj=connobj.cursor()
print(curobj)


data=curobj.execute('select * from emp')
print(next(data))
print(next(data))
print(next(data))
