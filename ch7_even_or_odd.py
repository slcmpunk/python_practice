# as for a number from the user, then save that string as an integer:
number = input("Enter a number and I'll tell you if it's even or odd: ")
number = int(number)

# If number has no remainder when divided by 2, it's even. Else it's odd:
if number % 2 == 0:
    print(f"\nThe number {number} is even.")
else:
    print(f"\nThe number {number} is odd.")