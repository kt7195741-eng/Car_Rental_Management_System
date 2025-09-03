class Inventory:
    def __init__(self, cars):
        self.cars = cars

    def add_car(self, car):
        self.cars.append(car)
        print("Car added successfully!")

    def update_car(self, car_id, make, model, year, available, price):
        for car in self.cars:
            if car.car_id == car_id:
                car.update_details(make, model, year, available, price)
                print("Car updated successfully!")
                return
        print("Car not found.")

    def remove_car(self, car_id):
        self.cars = [car for car in self.cars if car.car_id != car_id]
        print("Car removed successfully!")