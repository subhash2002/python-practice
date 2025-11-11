class mock:
    def __init__(self):
        self.__a=21
        print(self.__a)
    
    def m1(self):
        return (self.__a)
    
    def __m2(self):
        return 'this is private'
    def m3(self):
        return self.__m2()

obj1=mock()
print(obj1.m1())
print(obj1.m3())










class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):  # Overloading the '+' operator
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):  # Customizing the string representation
        return f"({self.x}, {self.y})"

p1 = Point(2, 3)  # Point 1
p2 = Point(4, 5)  # Point 2
p3 = Point(4, 5)

result = p1 + p2 +p3 # Python interprets this as: p1.__add__(p2)
print(result)  # Python interprets this as: result.__str__()
