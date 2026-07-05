def input_temperature(temp_str: str):
    try:
        return print(int(temp_str))
    except ValueError:
        print("Error, wrong input. Try using numbers instead")
        return None

def test_temperature():
    print("Input data is '25'")
    input_temperature("25")
    print("Input data is 'abc'")
    input_temperature("abc")
    print("\nAll test completed - program didn't crash!")

if __name__ == "__main__":
    test_temperature()