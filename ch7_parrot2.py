# a simple program that will "parrot" the message entered back to the user
# run the program until the user quits

# Ask the user for input, and include instructions to quit the program:
prompt = "\nTell me something and I will repeat it back to you: "
prompt += "\nEnter 'quit' to end the program. \n> "

# Create the variable message to save the user's input to
message = ""

# Run the program as long as the user's input is not quit
while message != 'quit':
# print the user's input back to them, which we saved in variable message
    message = input(prompt)
# don't print quit back to them if they decide to quit
    if message != 'quit':
        print(message)