class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.engine = self.Engine()  # Create an instance of the nested class

    def display_car_info(self):
        print(f"Car: {self.make} {self.model}")
        self.engine.display_engine_info()

    class Engine:
        def __init__(self):
            self.cylinders = 4
            self.horsepower = 150

        def display_engine_info(self):
            print(f"Engine: {self.cylinders} cylinders, {self.horsepower} HP")
my_car = Car("Toyota", "Corolla")
my_car.display_car_info()
