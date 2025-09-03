import csv
from car import Car

class Data:
    @staticmethod
    def load_cars(filename):
        cars = []
        try:
            with open(filename, mode="r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    cars.append(Car(row["Car ID"], row["Make"], row["Model"], row["Year"], row["Available"], float(row["Price"])))
        except FileNotFoundError:
            print("No car data found, starting fresh.")
        return cars

    @staticmethod
    def save_cars(filename, cars):
        with open(filename, mode="w", newline="") as file:
            fieldnames = ["Car ID", "Make", "Model", "Year", "Available", "Price"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for car in cars:
                writer.writerow({
                    "Car ID": car.car_id,
                    "Make": car.make,
                    "Model": car.model,
                    "Year": car.year,
                    "Available": car.available,
                    "Price": car.price
                })