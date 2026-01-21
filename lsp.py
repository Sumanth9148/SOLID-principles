class Bird:
    pass

class FlyingBird(Bird):
    def fly(self):
        print("Flying")

class Hen(FlyingBird):
    def fly(self):
        print("Hen flies short distances")

class Penguin(Bird):

    def swim(self):
        print("Penguin is swimming")


birds = [Hen(), FlyingBird()]

for b in birds:
    b.fly()
