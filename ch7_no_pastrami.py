# Using the first sandwich_orders from ch7_deli.py, make sure the sandwich
# 'pastrami' appears in the list at least three times. Add code near the 
# beginning if your program to print a message saying the deli has run out
# of pastrami, then use a while loop to remove all occurrances of pastrami
# from sandwich_orders. Make sure no pastrami sandwiches end up in 
# finished_sandwiches.

# Create a list of sandwich orders, and empty list to store completed orders
sandwich_orders = ['grilled cheese', 'pastrami', 'patty melt', 'pastrami', 'blt', 'peanut butter and jelly', 'pastrami']
finished_sandwiches = []

# Print a message 86 pastrami, remove all orders of pastrami from queue"
print("The deli has ran out of pastrami")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
    continue

# Remove last item from orders list, print a message making it, move the order
# to finished list
while sandwich_orders:
    current_order = sandwich_orders.pop()
    print(f"\nFinished making {current_order}.")
    finished_sandwiches.append(current_order)

# Print the orders made in a list
print(f"\nCompleted sandwich orders: {finished_sandwiches}")

