class GardenError(Exception):
    def __init__(self, message="Something is not right in the Garden"):
        super().__init__(message)
    
class PlantError(GardenError):
    def __init__(self, message="Unknown Plant Error"):
        super().__init__(message)

def water_plant(plant_name):
    if plant_name == "" or plant_name is None:
        raise PlantError(f"Invalid name: plant name cannot be empty or None, returning to main.")
    if plant_name == plant_name.capitalize():
        print(f"Plant {plant_name} watered successfully")
    else:
        raise PlantError(f"Invalid name: '{plant_name}' must be capitalized")

def test_watering_system(plant_name):
    print("Opening the watering system...")
    try:
        water_plant(plant_name)
    except Exception as e:
        print(f"Plant error detected: {e}")
        return None
    finally:
        print("Watering system closed")

if __name__ == "__main__":
    print("\n=== Garden Watering System ===")
   
    print("\nTesting 'Peony'")
    test_watering_system("Peony")
    
    print("\nTesting 'tulip'")
    test_watering_system("tulip")
    
    print("\nTesting 'Lily'")
    test_watering_system("Lily")
    
    print("\nTesting empty string")
    test_watering_system("")
    
    print("\nCleanup always happens, even with errors!")