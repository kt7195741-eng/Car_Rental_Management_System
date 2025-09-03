class Invoice:
    def __init__(self, car_id, customer_name, price):
        self.car_id = car_id
        self.customer_name = customer_name
        self.price = price

    def generate_invoice(self):
        print("\n--- Invoice ---")
        print(f"Car ID: {self.car_id}")
        print(f"Customer: {self.customer_name}")
        print(f"Price: ${self.price}")
        print("---------------")