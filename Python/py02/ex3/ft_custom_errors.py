class GardenError(Exception):
    def __init__(self, message="Something is not right in the Garden"):
        super().__init__(message)
    
class PlantError(GardenError):
    def __init__(self, message="Unknown Plant Error"):
        super().__init__(message)
    
class WaterError(GardenError):
    def __init__(self, message="Oh dear, you should check your water reservoir at once!"):
        super().__init__(message)

def plant_test():
    try:
        raise PlantError()
    except PlantError as pe:
        print(f"PlantError found: {pe}")
    
def water_test():
    try:
        raise WaterError()
    except WaterError as we:
        print(f"WaterError found: {we}")

def test_test():
    try:
        raise PlantError()
    except GardenError as ge:
        print(f"GardenError caught: {ge}")
    
    try:
        raise WaterError()
    except GardenError as ge:
        print(f"GardenError caught: {ge}")
    
    try:
        raise GardenError()
    except GardenError as ge:
        print(f"GardenError caught: {ge}")

if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    
    print("\nTesting PlantError...")
    plant_test()
    
    print("\nTesting WaterError...")
    water_test()
    
    print("\nTesting catching all garden errors...")
    test_test()
    
    print("\nAll custom error types work correctly!")
