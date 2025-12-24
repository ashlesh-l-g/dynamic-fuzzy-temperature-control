from fuzzySystem import get_ac_control

# Get user input
temp = float(input("Enter Temperature (°C): "))
hum = float(input("Enter Humidity (%): "))
ppl = int(input("Enter Number of People: "))

# Compute fuzzy output
ac_output = get_ac_control(temp, hum, ppl)
print(f"Recommended AC Control Output: {ac_output:.2f}")
