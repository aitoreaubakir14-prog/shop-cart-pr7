class Product:
    def __init__(self, name, price, qty):
        self._name = name
        self._price = price
        self._qty = qty

    def __str__(self):
        return f"{self._name}: {self._price} тг x {self._qty}"

    def total(self):
        return self._price * self._qty
