# A movie theater charges different ticket prices depending on a person's age
# If a person is under age 3, the ticket is free
# If a person is between 3-12, the ticket is $10
# If a person is over 12, the ticket is $15
# Write a while loop in asking a user's age and tell them their ticket price

# start the loop 
while True:
    # ask for the user's age, if it's the 'quit' then stop the program
    prompt = "Tell me your age and to find your ticket price to the movie: ('quit to exit')"
    age = input(prompt)
    if age == 'quit':
        break
    # convert their age input to an integer for conditional testing:
    age = int(age)
    # save the 3 price points to variables:
    under_3 = 'FREE'
    between_3_and_12 = '$10'
    over_12 = '$15'


    if age > 12:
        print(f"Your ticket price is {over_12}.")
    elif age < 3:
        print(f"Your ticket price is {under_3}")
    else:
        print(f"Your ticket price is {between_3_and_12}")