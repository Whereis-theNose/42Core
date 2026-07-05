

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
    
if __name__ == "__main__":
    plant1 = Plant("Oak", 18, 68)

    print("=== Garden Security System ===")
    plant1.show()
    
    print("\nSetting the height to 8cm and age to 20 days\n")
    plant1.set_height(8)
    plant1.set_age(20)
    
    print("\nSetting the height to -5cm and age to -10 days\n")
    plant1.set_height(-5)
    plant1.set_age(-10)

    print(f"\nCurrent state: {plant1._name}: {plant1.get_height()}cm, {plant1.get_age()} days old")