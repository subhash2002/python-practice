def singleton(args):
    d={}
    print('single')
    def inner():
        if 'a'not in d:
            d['a']=args()
        return d['a']
    return inner

@singleton
class movie1:
    def __init__(self):
        self.maxtic=200

    def booking(self):
        print(f'Avaiable seats {self.maxtic}')
        seats=int(input('Enter no of seats: '))
        if seats==0:
            print('select atleast one seats')
        elif seats>self.maxtic:
            print('seats not avaiable')
        else:
            self.maxtic-=seats
            print('seats booked successfully')

print('-'*40)
@singleton
class movie2:
    def __init__(self):
        self.maxtic=200

    def booking(self):
        print(f'Avaiable seats {self.maxtic}')
        seats=int(input('Enter no of seats: '))
        if seats==0:
            print('select atleast one seats')
        elif seats>self.maxtic:
            print('seats not avaiable')
        else:
            self.maxtic-=seats
            print('seats booked successfully')




def paytm():
    print('Avaiable movies\n1)movie1\n2)movie2')
    select=int(input('select the screen: '))
    if select==1:
        obj=movie1()
        obj.booking()
    elif select==2:
        movie2().booking()
    else:
        print('movie not avaiable')

def bmys():
    print("Available movies :")
    available_movies = []
    if movie1().maxtic > 0:  # Check if seats are available for movie1
        available_movies.append("1) movie1")
    if movie2().maxtic > 0:  # Check if seats are available for movie2
        available_movies.append("2) movie2")

    if available_movies:
        print("\n".join(available_movies))  # Print only available movies
        select = int(input("Select the screen: "))
        if select == 1 and movie1().maxtic > 0:
            movie1().booking()
        elif select == 2 and movie2().maxtic > 0:
            movie2().booking()
        else:
            print("Invalid selection or no seats available.")
    else:
        print("No movies available with seats.")

bmys()
print('-'*30)
bmys()

bmys()

    
    
