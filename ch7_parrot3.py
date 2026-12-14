# a simple program that will "parrot" the message entered back to the user
# run the program until the user quits

# Ask the user for input, and include instructions to quit the program:
prompt = "\nTell me something and I will repeat it back to you: "
prompt += "\nEnter 'quit' to end the program. \n> "

# Create a flag called active, that keeps the programming running
active = True

# If Active is true, print the input message back to the user, if False quit
while active:
    message = input(prompt)

    if message == 'quit':
        active = False
    else:
        print(message)