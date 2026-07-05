class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
    
    def show(self):
        print(f"Created: {self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plant1 = Plant("Oak", 18, 68)
    plant2 = Plant("Sakura", 60, 130)
    plant3 = Plant("Cactus", 42, 100)
    plant4 = Plant("Pine", 30, 80)
    plant5 = Plant("Birch", 22, 50)

    print("=== Plant Factory Output ===")
    plant1.show()
    plant2.show()
    plant3.show()
    plant4.show()
    plant5.show()