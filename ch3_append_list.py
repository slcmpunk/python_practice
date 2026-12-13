# create an empty list to hold our motorcycles
motorcycles = []

# append a brand of motorcycle to the end of the list
motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')

# insert another brand to the list at the first slot in the index
motorcycles.insert(0, 'ducati')

# print list
print(motorcycles)

# remove the first item from the list
del motorcycles[0]

# print the updated list
print(motorcycles)

# delete last item from the list, and store it in a new variable
popped_motorcycle = motorcycles.pop()

# print the current list of motorcycles after popping, then print the popped motorcycle
print(motorcycles)
print(popped_motorcycle)

print(f"The last motorcycle I owned was a {popped_motorcycle}.")

# pop the first item in the list, and print a message with it's value
first_motorcycle = motorcycles.pop(0)
print(f"The first motorcycle I had was a {first_motorcycle}.")

# remove an item from the list using it's value, because we do not know what position it is in the list
motorcycles.append('ducati')
motorcycles.remove('yamaha')
print(motorcycles)

# now that the list is almost gone, make a new list with items to work with
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)

too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f"\n A {too_expensive.title()} is too expensive for me.")