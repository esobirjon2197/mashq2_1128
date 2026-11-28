class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def info(self):
        print(f"Mashina: {self.brand}")
        print(f"Rangi: {self.color}")

mashina = Car("Chevrolet", "Oq")
mashina.info()
