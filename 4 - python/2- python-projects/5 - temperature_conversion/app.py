# Temperature Conversion

temp_type= input("Enter the temperature(C/F): ").lower().strip()
temp = float(input("Enter your temperature: "))

# Conver C to F
if temp_type == 'c':
    temp = temp * 9/5 + 32 # °F = °C x 9/5 + 32
    print(f'The temperature is {round(temp,2)} °F')
elif temp_type == 'f':
    temp = (temp - 32) * 5/9 # °C = (°F - 32) x 5/9
    print(f'The temperature is {temp} °C.')
else:
    print(f'Your {round(temp_type,2)} is not a valid temperature type.')
