class Plant:
    def __init__(self, name, height, old):
        self.name = name
        self.height = height
        self.old = old
    
    def grow(self, growth):
        self.height += growth
        return(self.height)
    
    def age(self, days):
        self.old += days
        return (self.old)

   
if __name__ == "__main__":
    plant1 = Plant("Maple", 25, 48)
    start = plant1.height

    print(f"=== Garden Plant Growth ===\n\n{plant1.name}: {plant1.height}cm, {plant1.old} days old\n")
    for i in range(1, 8, 1):
        print(f"=== Day {i} ===")
        print(f"{plant1.name}: {round(plant1.grow(0.2), 2)}cm, {plant1.age(1)} days old!\n")
    
    finish = plant1.height
    print(f"Growth this week {round(finish - start, 2)}cm")
