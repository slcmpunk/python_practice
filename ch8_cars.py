# Write a function that stores info about a car in a dictionary. The function
# should always receive a manufacturer and a model name. It should then accept
# an arbitrary number of keyword arguments. Call the function with the required
# info and two other name-value pairs, such as a color, or an optional feature.
# Your function should work for a call like this one:
# car = make_car('ford', 'explorer', color='white', tow_package=True)
# Print the dictionary that's returned to make sure all the info is correct.

def car_info(make, model, **car_details):
    make = car_details['make']
    model = car_details['model']
    return car_details

car_details = {'ford', 'expidition',
               'rows= 3',
               'towing_package=True',
               'color=green',
}

print(car_details)