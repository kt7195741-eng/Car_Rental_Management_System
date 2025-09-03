class Car:
    def __init__(self, car_id, make, model, year, available, price):
        self.car_id = car_id
        self.make = make
        self.model = model
        self.year = year
        self.available = available
        self.price = price

    def update_details(self, make, model, year, available, price):
        self.make = make
        self.model = model
        self.year = year
        self.available = available
        self.price = price

    def __str__(self):
        return f"{self.car_id}: {self.make} {self.model} ({self.year}) - Available: {self.available}, Price: ${self.price}"