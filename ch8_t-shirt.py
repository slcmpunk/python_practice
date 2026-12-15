# Write a function called make_shirt() that accepts a size and the text
# of a message that should be printed on the shirt. The function should
# print a sentence summarizing the size of the shirt and message printed
# on it. Call the function once using positional arguments to make a shirt,
# call the function a second time using keyword arguments.


def make_shirt(size, message):
    """using inputs for size and custom message, print a message to the user
     confirming their selections"""
    print("Please review your order details before continuing to payment.") 
    print(f"\nSize: {size} \nMessage: {message}")
make_shirt('Small', "Learning Python is cool.")