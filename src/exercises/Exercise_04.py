first_name = input("Please enter your first name:\n")
middle_name = input("Please enter your middle name:\n")
last_name = input("Please enter your last name:\n")

initials = f"{first_name[0].upper()}.{middle_name[0].upper()}.{last_name[0].upper()}"

print(f"Hi, your initials are {initials}")
