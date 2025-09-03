from utils import authenticate_user
from car import Car
from rental import Rental
from inventory import Inventory
from history import History
from search import Search
from display import Display
from data import Data

def main():
    cars = Data.load_cars("cars.csv")
    history = History()
    inventory = Inventory(cars)

    while True:
        print("\n--- Car Rental System ---")
        print("1. Rent a Car")
        print("2. Return a Car")
        print("3. Display Cars")
        print("4. Add Car")
        print("5. Update Car")
        print("6. Remove Car")
        print("7. Search Cars")
        print("8. View Rental History")
        print("9. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            car_id = input("Enter Car ID: ")
            customer = input("Enter Customer Name: ")
            rental = Rental(car_id, customer)
            rental.rent_car(cars, history)

        elif choice == "2":
            car_id = input("Enter Car ID: ")
            rental = Rental(car_id, "")
            rental.return_car(cars, history)

        elif choice == "3":
            Display.show_cars(cars)

        elif choice == "4":
            car_id = input("Enter Car ID: ")
            make = input("Enter Make: ")
            model = input("Enter Model: ")
            year = input("Enter Year: ")
            price = float(input("Enter Price: "))
            new_car = Car(car_id, make, model, year, "Yes", price)
            inventory.add_car(new_car)

        elif choice == "5":
            car_id = input("Enter Car ID: ")
            make = input("Enter New Make: ")
            model = input("Enter New Model: ")
            year = input("Enter New Year: ")
            availability = input("Enter Availability (Yes/No): ")
            price = float(input("Enter New Price: "))
            inventory.update_car(car_id, make, model, year, availability, price)

        elif choice == "6":
            car_id = input("Enter Car ID to Remove: ")
            inventory.remove_car(car_id)

        elif choice == "7":
            field = input("Search by (make/model/year/availability/price): ")
            value = input("Enter value: ")
            Search.search_car(cars, field, value)

        elif choice == "8":
            history.display_history()

        elif choice == "9":
            Data.save_cars("cars.csv", cars)
            history.save_history("history.csv")
            print("Data saved. Exiting...")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    if authenticate_user():
        main()