class Car:
    def __init__(self, brand, model, year):  # double underscores
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.brand} {self.model}, year: {self.year}")

my_car = Car("Toyota", "Corolla", 2025)
my_car.display_info()
