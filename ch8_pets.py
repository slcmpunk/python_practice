# Positional arguments
def describe_pet(animal_type, pet_name):
    """Display info about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('hamster', 'harry')

# Multiple function calls:
describe_pet('dog', 'willie')

# Order matters:
describe_pet('harry', 'hamster')

# Keyword arguments:
describe_pet(animal_type='fish', pet_name='President Rushmore')

# Default values:
def describe_your_pet(pet_name, type_of_animal='dog'):
    """Assuming all results are dogs by default, accept a name as parameter"""
    print(f"My {type_of_animal}'s name is {pet_name.title()}.")
describe_your_pet('freddie')
describe_your_pet(pet_name='maude', type_of_animal='llama')
describe_your_pet('Yuzu', type_of_animal='chicken')