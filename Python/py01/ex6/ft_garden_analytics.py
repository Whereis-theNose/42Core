

class Plant:
    growth_count = 0
    age_count = 0
    show_count = 0

    def __init__(self, name, height, age):
        self._name = name
        self._height = height
        self._age = age
    
    def show(self):
        print(f"{self._name}: {self._height}cm, {self._age} days old")
        type(self).show_count += 1
    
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
        type(self).growth_count += 1
        return self._height
    
    def age(self, days):
        self._age += days
        type(self).age_count += 1
        return (self._age)
    
    def check_age(days):
            return days >= 365
    check_age = staticmethod(check_age)

    class Stats:
        def __init__(self):
            self.gcount = Plant.growth_count
            self.acount = Plant.age_count
            self.scount = Plant.show_count
        
        
    @classmethod
    def anon_plant(cls,):
        return cls("Unknown plant", 0, 0)


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self._color = color
    
    def bloom(self):
        if self.get_age() < 30:
            print(f"{self._name} has not bloomed yet")
            return False
        print(f"{self._name} is blooming beautifully!")
        return True
   
    def show(self):
        super().show()
        print(f"Color: {self._color}")

class Seed(Flower):
    growth_count = 0
    age_count = 0
    show_count = 0
    def __init__(self, name, height, age, color, seeds):
        super().__init__(name, height, age, color)
        self.seeds = seeds

    def show(self):
        super().show()
        if self._age >= 30:
            self.seeds += 13
        print(f"{self.seeds} seeds")      
    

class Tree(Plant):
    shade_call = 0

    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
    
    def produce_shade(self):
        print(f"Tree {self._name} now produces a shade of {self._height}cm long and {self._trunk_diameter}cm wide.")
        type(self).shade_call += 1
    
    def show(self):
        super().show()
        print("Trunk diameter:", self._trunk_diameter)

class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

def statshow(cls):
    print(f"[statistics for {cls._name}]")
    print(f"Stats: {cls.growth_count} grow, {cls.age_count} age, {cls.show_count} show")


if __name__ == "__main__":
    print ("=== Garden statistics ===")
    print("Is 50 days more than a year? ->", Plant.check_age(50))
    print("Is 500 days more than a year? ->", Plant.check_age(500))
    
    print("\n=== Flower ===")
    flower = Flower("Peony", 17, 20, "Periwinkle")
    flower.show()
    flower.bloom()
    statshow(flower)
    print(f"[asking the {flower._name} to grow and bloom]")
    flower.grow(15)
    flower.age(26)
    flower.show()
    flower.bloom()
    statshow(flower)

    print("\n=== Tree ===")
    tree = Tree("Peach", 76, 113, 30)
    tree.show()
    statshow(tree)
    print(f"{tree.shade_call} shade")
    print(f"[asking the {tree._name} to produce shade]")
    tree.produce_shade()
    statshow(tree)
    print(f"{tree.shade_call} shade")

    print("\n=== Seed ===")
    seed = Seed("Lotus", 17, 24, "Purple", 0)
    seed.show()
    seed.bloom()
    print(f"[make {seed._name} grow, age and bloom]")
    seed.grow(12)
    seed.age(17)
    seed.show()
    seed.bloom()
    statshow(seed)

    print("\n=== Anonymous ===")
    anon = Plant.anon_plant()
    anon.show()
    statshow(anon)