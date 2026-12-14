# Write a prompt for the user
prompt = "\nPlease enter the name of a city you have visited: "
prompt += "\n(Enter 'quit' when you are finished.)\n >"

# The program will run forever until it hits a break:
while True:
# Save the user's input to the variable city
    city = input(prompt)
# Break if the user enters quit:
    if city == 'quit':
        break
# print a message back to the user about their input city
    else:
        print(f"I'd love to go to {city.title()}!")