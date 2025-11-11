class mock():
    _c=45
    d='this is protected'
    def __init__(self):
        self.a=0
        self._b=23
        
    @classmethod
    def m1(cls):
        return cls()
    
    def _returned(cls):
        print( cls.d)
        
obj1=mock.m1()
print(obj1._b)
obj1._returned()

print(mock._c)