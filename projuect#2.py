'''project 2'''

from datetime import datetime

all = []


class Car:
    def __init__(self, brand, model, year, color, number_of_doores):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.number_of_doores = number_of_doores

    def unavailable(self):
        print(f"This '{self.brand}' is not available")

    def available(self):
        print(f"This '{self.brand}' is available")

    def get_info(self):
        return f"{self.brand}, {self.model}, {self.year}, {self.color}, {self.number_of_doores}"


class Toyota(Car):
    def __init__(self, brand, model, year, color, number_of_doores):
        super().__init__(brand, model, year, color, number_of_doores)


class Ford(Car):
    def __init__(self, brand, model, year, color, number_of_doores):
        super().__init__(brand, model, year, color, number_of_doores)


class Cheverolet(Car):
    def __init__(self, brand, model, year, color, number_of_doores):
        super().__init__(brand, model, year, color, number_of_doores)


class BMW(Car):
    def __init__(self, brand, model, year, color, number_of_doores):
        super().__init__(brand, model, year, color, number_of_doores)


toyota = Toyota("Toyota", "Corolla cross", 2025,
                "silver", "Doors 5(including rearhatch)")

ford = Ford("Ford", "Mustang Mach-E", 2025,
            "blue", "Doors 5(including rearhatch)")

bmw = BMW("BMW", "i3", 2027, "black", "Doors 4(traditional sedan)")


cheverolet = Cheverolet("Cheverolet", "Bolt", 2026, "whitsmoke",
                        "Doors 4(traditional sedan)")

print("Pick you want to rent a car and i will give you the info!\n we have 'Toyota' 'Ford' 'Bmw' 'Cheverolet'")
while True:
    user = input("For info type they brand: ").lower()
    if user in 'toyota':
        print(toyota.get_info())
        toyota.unavailable()
        print(f"This car is avilible on {datetime(2025, 8, 27)}")
    elif user == 'ford':
        print(ford.get_info())
        ford.available()
    elif user == 'bmw':
        print(bmw.get_info())
        bmw.unavailable()
        print(f"This car is avilible on {datetime(2025, 9, 8)}")
    elif user == 'cheverolet':
        print(cheverolet.get_info())
        cheverolet.unavailable()
    else:
        print("Type 'Toyota' 'Ford' 'Bmw' 'Cheverolet'")

    print("To quit type 'Q'")
    if user == 'q':
        break
print("Thank You for visting us.")
