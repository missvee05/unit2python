child_price = 5
adult_price = 10
senior_price = 8

child_tickets = int(input("How many child tickets would you like?\n"))
adult_tickets = int(input("How many adult tickets would you like?\n"))
senior_tickets = int(input("How many senior tickets would you like?\n"))

total_price = (child_tickets * child_price) + (adult_tickets * adult_price) + (senior_tickets * senior_price)

print(f"Total Price: £{total_price}")
