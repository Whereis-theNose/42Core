

class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
    
    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

if __name__ == "__main__":
    plant1 = Plant("Oak", 18, 68)
    plant2 = Plant("Sakura", 60, 130)
    plant3 = Plant("Cactus", 42, 100)

    print("=== Garden Plant Registry ===")
    plant1.show()
    plant2.show()
    plant3.show()