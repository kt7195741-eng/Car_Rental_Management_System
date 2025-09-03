class Search:
    @staticmethod
    def search_car(cars, field, value):
        for car in cars:
            if str(getattr(car, field, "")).lower() == value.lower():
                print(car)