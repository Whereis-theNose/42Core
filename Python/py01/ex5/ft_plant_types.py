
class Plant:
    def __init__(self, name, height, age):
        self._name = name
        self._height = height
        self._age = age
    def show(self):
        print(f"{self._name}: {self._height}cm, {self._age} days old")
    
    def set_height(self, height):
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {self._height}cm")
    
    def set_age(self, age):
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age
        print(f"Age updated: {self._age} days")

    def get_height(self):
        return (self._height)

    def get_age(self):
        return (self._age)
    
    def grow(self, growth):
        self._height += growth
        return(self._height)
    
    def age(self, days):
        self._age += days
        return (self._age)


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self._color = color
    
    def bloom(self, age):
        if self._age < 30:
            print(f"{self._name} has not bloomed yet")
            return
        print(f"{self._name} is blooming beautifully!")

class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
    
    def produce_shade(self):
        print(f"Tree {self._name} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide.")

class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

if __name__ == "__main__":

    print("=== Garden Plant Types ===\n")
    print("=== Flower")
    flower = Flower("Rose", 30, 20, "White")
    flower.show()
    print("Color:", flower._color)
    flower.bloom(flower.get_age())
    print(f"\n[asking the {flower._name} to bloom]")
    flower.set_age(38)
    flower.show()
    print("Color:", flower._color)
    flower.bloom(flower.get_age())

    print("\n=== Tree")
    tree = Tree("Oak", 70, 100, 30)
    tree.show()
    print(f"Trunk Diameter: {tree._trunk_diameter}cm")
    print(f"[asking the {tree._name} to produce shade]")
    tree.produce_shade()

    print("\n=== Vegetable")
    vegetable = Vegetable("Carrot", 5, 10, "Fall", 0)
    vegetable.show()
    print(f"Harvest Season: {vegetable._harvest_season}")
    print(f"Nutritional Value: {vegetable._nutritional_value}")
    print(f"\n[{vegetable._name} is growing and aging for 30 days...]")
    vegetable.grow(15)
    vegetable.age(30)
    vegetable._nutritional_value = 15
    vegetable.show()
    print("Harvest season:", vegetable._harvest_season)
    print("Nutritional value:", vegetable._nutritional_value)