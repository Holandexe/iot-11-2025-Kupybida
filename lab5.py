from enum import Enum
import random

class Taste(Enum):
    SWEET = 1
    SOUR = 2
    NEUTRAL = 3

class Topping(Enum):
    lemon_juice = Taste.SOUR
    yogurt = Taste.NEUTRAL
    chocolate = Taste.SWEET

class Fruit:
    def init(self, name, size, color, taste: Taste):
        self.name = name
        self.size = size
        self.color = color
        self.taste = taste

    def repr(self):
        return self.name

class FruitSalad:
    def init(self, fruits):
        self.fruits = fruits
        self.topping = None

    def choose_topping(self):
        self.topping = random.choice(list(Topping))
        return self.topping

    def mix(self):
        random.shuffle(self.fruits)
        return self.fruits


apple = Fruit("Apple", "medium", "red", Taste.SWEET)
lemon = Fruit("Lemon", "small", "yellow", Taste.SOUR)
banana = Fruit("Banana", "medium", "yellow", Taste.SWEET)
grape = Fruit("Grape", "small", "purple", Taste.NEUTRAL)

salad = FruitSalad([apple, lemon, banana, grape])

print("Випадковий топінг:", salad.choose_topping())
print("Перемішані фрукти:", salad.mix())