import csv

class History:
    def __init__(self):
        self.records = []

    def add_history(self, car_id, customer_name, action):
        self.records.append((car_id, customer_name, action))

    def display_history(self):
        print("\nRental History:")
        for record in self.records:
            print(record)

    def save_history(self, filename):
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Car ID", "Customer", "Action"])
            writer.writerows(self.records)