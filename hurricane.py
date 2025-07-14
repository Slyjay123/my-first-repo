def check(windspeed):
    if windspeed >=200:
        print("Hurricane is significant")
    elif windspeed >=100:
        print("Hurricane is mild")
    elif windspeed <100:
        print("Hurricane is insignifcant")
    else:
        print("Invalid entry!")

    
#print(check(100))
windspeed = int(input("enter number to check wind speed:  "))
print(check(windspeed))


