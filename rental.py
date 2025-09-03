from invoice import Invoice

class Rental:
    def __init__(self, car_id, customer_name):
        self.car_id = car_id
        self.customer_name = customer_name

    def rent_car(self, cars, history):
        for car in cars:
            if car.car_id == self.car_id and car.available == "Yes":
                car.available = "No"
                print("Car rented successfully!")
                history.add_history(self.car_id, self.customer_name, "Rented")
                invoice = Invoice(self.car_id, self.customer_name, car.price)
                invoice.generate_invoice()
                return
        print("Car not available.")

    def return_car(self, cars, history):
        for car in cars:
            if car.car_id == self.car_id and car.available == "No":
                car.available = "Yes"
                print("Car returned successfully!")
                history.add_history(self.car_id, self.customer_name, "Returned")
                return
        print("Car not found or already returned.")