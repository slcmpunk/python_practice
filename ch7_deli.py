# Make a list called sandwich_orders and fill it with the names of various
# sandwiches. Then make an empty list called finished_sandwiches. Loop
# through the list of sandwich orders and print a message for each order,
# such as I made your tuna sandwich. As each sandwich is made, move it to
# the list of finished sandwiches. After all the sandwiches have been made,
# print a message listing each sandwich that was made.

# Create a list of sandwich orders, and empty list to store completed orders
sandwich_orders = ['grilled cheese', 'patty melt', 'blt', 'peanut butter and jelly']
finished_sandwiches = []

# As long as there are items in the list of orders, print a message for
# current order, then remove the last item from the list and move it to
# finished_sandwiches.
while sandwich_orders:
    for sandwich in sandwich_orders:
        print(f"I have made your {sandwich}.")
        current_order = sandwich_orders.pop()
        finished_sandwiches.append(current_order)
# When the while loop completes, print the list of finished sandwiches.
print(f"\nCompleted sandwich orders: {finished_sandwiches}")
