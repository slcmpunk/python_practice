# Ask the user for a number, then report whether the number is a multiple of 10 or not.

# as the user for a number
number = input("I can tell you whether a number is a multiple of 10! Please enter any number: ")
number = int(number)

# use modulo operator to calculate if there is a remainder when divided by 10:
# if there is no remainder, then it is not a multiple of 10

if number % 10 == 0:
    print(f"\nThe number {number} is a multiple of 10!")
else:
    print(f"\nThe number {number} is NOT a multiple of 10.")