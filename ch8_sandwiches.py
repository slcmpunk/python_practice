# Write a function that accepts a list of items a person wants on a sandwich.
# The function should have one parameter that collects as many items as the
# function call provides, and it should print a summary of the sandwich
# that's being ordered. Call the function three times, using a different
# number of arguments each time.

def create_sandwich(*toppings):
    print(f"You order summary is below, one sandwich with: ")
    for topping in toppings:
        print(f"- {topping}")
    print("\nOrder complete!")

create_sandwich('bacon', 'mayo', 'lettuce', 'tomato')
create_sandwich('mayo', 'lettuce', 'tomato')
create_sandwich('cheese')