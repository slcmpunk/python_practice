# Write a function called describe_city() that accepts the name of a city
# and its country. The function should print a simple sentence such as
# "Reykjavic is in Iceland". Give the parameter for the country a default
# value. Call your function for three different cities, at least one of which
# is not in the default country.

def describe_city(city, country='USA'):
    """Print a city and the country(defaults to country)"""
    print(f"The city of {city.title()} is in {country.upper()}.")
describe_city('boston')
describe_city('new York')
describe_city('Toronto', 'canada')