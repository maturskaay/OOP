class vehicle:
    def __init__(self, brand, year):
        self.brand= brand
        self.year = year

    def start(self):
        print(f"{self.brand} is starting.....")

class car(vehicle):
    def __init__(self, brand, model, year):
        super().__init__(brand, year)
        self.model=model

    def display_info(self):
        print(f"{self.brand} {self.model}, year: {self.year}")

my_car= car("honda", "civic", 2021)
my_car.start()
my_car.display_info()