# write a loop that prompts the user to enter a series of pizza toppings
# until they enter a 'quit' value. As they enter each topping, print a 
# message saying you'll add that topping to their pizza.


active = True

# Ask user what toppings they'd like on their pizza, repeat after each input
while active:
    prompt = "What toppings would you like on your pizza? "
    prompt += "\n(Enter 'quit' to quit): "
    
    # Save their input to the variable toppings
    toppings = input(prompt)
    
    # Break the while loop and stop the program if user inputs 'quit'
    if toppings == 'quit':
        active = False
    # Print a message confirming you're adding the input toppings to the pizza
    else:
        print(f"Adding {toppings} to your pizza...")


