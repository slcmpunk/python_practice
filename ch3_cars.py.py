# make a list of cars, then print the list 
cars = ['bmw', 'honda', 'toyota', 'suzuki', 'audi', 'nissan']
print(cars)

# now sort the list alphabetically, and print the list
cars.sort()
print(cars)

# reverse the alphabetical order to z-a
cars.sort(reverse=True)
print(cars)

# let's make a new list in the original order now to work with
cars = ['bmw', 'honda', 'toyota', 'suzuki', 'audi', 'nissan']
print(f"This is the original list: {cars}.")

print("\nHere is the sorted list:")
print(sorted(cars))

print("Hers is the original list again:")
print(cars)

print(len(cars))