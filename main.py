"temp above 100 is fever is significant"
"temp between 45 and 99 fever is mild"
"temp below 45 fever is insignificant"
temp=int(input("enter temperature"))
if temp > 100:
    print("fever is: significant")
elif 45 >= temp <= 99:
    print("fever is: mild")
elif temp < 45:
    print("fever is: insignificant")
else:
    print("invalid entry")
