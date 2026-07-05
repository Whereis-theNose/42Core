def input_temperature(temp_str: str):
    try:    
        if int(temp_str) < 0:
            raise Exception(f"{temp_str}˚C is too cold for plants (min 0˚C)")
        elif int(temp_str) > 40:
            raise Exception(f"{temp_str}˚C is too hot for plants (max 40˚C)")
        return print(int(temp_str))
    except ValueError:
        print("Error, try entering numbers!")
        return None
    except Exception as ex:
        print(ex)
        return None

def test_temperature():
    print("Input data is '25'")
    input_temperature("25")
    print("Input data is 'abc'")
    input_temperature("abc")
    print("Input data is '100'")
    input_temperature("100")
    print("Input data is '-50'")
    input_temperature("-50")
    print("\nAll test completed - program didn't crash!")

if __name__ == "__main__":
     test_temperature()