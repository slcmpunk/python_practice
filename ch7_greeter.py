# Practice with input
# Ask a user to enter their name, and then greet them with their input

name = input("Please enter your name: ")
print(f"Hello {name}")

prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"Hello {name}!")