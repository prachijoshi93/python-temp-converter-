unit = input("is this temprature is celcius or fahrenheit (C/F): ").upper()
temp = float(input("please enter the temprature: "))

if unit=="C":
    temp=round((9*temp)/5+32,1)
    print(f"the temprature in Fahrenheit is: {temp} F")

elif unit =="F":
    temp=round((temp-32)*5/9,1)
    print(f"the temprature in celcius is: {temp} C")

else:
    print(f"{unit} is an invalid unit of measurement")

