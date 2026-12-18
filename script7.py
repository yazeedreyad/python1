class Animal:
    def __init__(self, color, weight):
        self.color = color
        self.weight = weight

    def move(self):
        print('the animal moved')


class Dog(Animal):
    def __init__(self, color, weight):
        super().__init__(color, weight)

    def makesound(self):
        print('the dog sound is haw haw ')


class Cat(Animal):
    def __init__(self, color, weight):
        super().__init__(color, weight)

    def makesound(self):
        print('the cat sound is meaw meaw ')


a1 = Dog('black', 30)
a2 = Cat('white', 5)

print(a1.color)
print(a1.weight)
a1.makesound()
print(a2.color)
print(a2.weight)
a2.makesound()
