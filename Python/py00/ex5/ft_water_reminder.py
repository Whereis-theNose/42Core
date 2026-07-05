def ft_water_reminder():
    days = int(input("Days since last watering: "))
    if (days > 2):
        return(print("Water the plants!"))
    else:
        return(print("Plants are fine"))
