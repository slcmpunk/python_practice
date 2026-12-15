# Passing an arbitrary number of arguments:
# arbitrary arguments must be placed last if the function accepts positional
# and arbitrary arguments:
def make_pizza(size, *toppings):
    """Summarize the pizza requested."""
    print(f"\nMaking a {size}-inch pizza with the following toppings: ")
    for topping in toppings:
        print(f"- {topping}")

