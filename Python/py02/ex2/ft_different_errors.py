def garden_operations(operation_number):
    if operation_number == 0:
        raise ValueError("Bad data provided")
    elif operation_number == 1:
        raise ZeroDivisionError("Cannot divide by zero")
    elif operation_number == 2:
        raise FileNotFoundError("File does not exist")
    elif operation_number == 3:
        raise TypeError("Cannot mix incompatible types")

def test_error_types():
    for operation_num in range(5):
        try:
            print(f"Testing operation {operation_num}...")
            garden_operations(operation_num)
            print(f"Operation {operation_num} completed successfully\n")
        except ValueError as ve:
            print(f"ValueError caught: {ve}\n")
        except ZeroDivisionError as zde:
            print(f"ZeroDivisionError caught: {zde}\n")
        except FileNotFoundError as fnfe:
            print(f"FileNotFoundError caught: {fnfe}\n")
        except TypeError as te:
            print(f"TypeError caught: {te}\n")

if __name__ == "__main__":
    print("=== Garden Error Types Demo ===\n")
    test_error_types()
    print("Program completed - all errors were handled!")