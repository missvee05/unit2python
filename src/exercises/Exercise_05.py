import math

length = float(input("Please enter the length of the wall:\n"))
height = float(input("Please enter the height of the wall:\n"))

area = length * height
cans_needed = round(area / 20 + 0.4999999)

print(f"You require {cans_needed} cans of paint.")
