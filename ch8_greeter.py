# The first example of writing a simple function.

# We define a function greet_user that takes one parameter, the username var,
# and greets the username:
def greet_user(username):
    """Display a simple greeting."""
    print(f"Hello, {username.title()}!")
# When we write the function call, we pass in the username argument:
greet_user('jesse')
