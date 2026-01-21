class Placeable:
    def place_order(self):
        pass


class Cancellable:
    def cancel_order(self):
        pass


class Returnable:
    def return_order(self):
        pass


class DigitalOrder(Placeable, Cancellable):
    def place_order(self):
        print("Placing digital order")

    def cancel_order(self):
        print("Cancelling digital order")


class PhysicalOrder(Placeable, Cancellable, Returnable):
    def place_order(self):
        print("Placing physical order")

    def cancel_order(self):
        print("Cancelling physical order")

    def return_order(self):
        print("Returning physical order")


d = DigitalOrder()
d.place_order()
d.cancel_order()

p = PhysicalOrder()
p.return_order()
