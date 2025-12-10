class Car:
    def __init__(self, model_name, year, mileage_kmpl):
        self.model_name = model_name
        self.year = year
        self.mileage_kmpl = mileage_kmpl

    def display_info(self):
        print(f"Model Name: {self.model_name}")
        print(f"Year: {self.year}")
        print(f"Mileage: {self.mileage_kmpl} km/l")

t2 = Car("BMW M5", 2025, 0)
t2.display_info()
t = Car("Toyota Corolla", 2020, 18)
t.display_info()
