# White a function called city_country() that takes in the name of a city
# and its country. The function should return a string formatted like this:
# "Santiago, Chile"
# Call your function with at least three city-country pairs, and print the 
# values that are returned.

def city_country(city, country):
    """Neatly displays a city and country pair"""
    print(f"\n{city.title()}, {country.title()}")
city_country('raleigh', 'united states of america')
city_country('boston', 'usa')
city_country('london', 'england')