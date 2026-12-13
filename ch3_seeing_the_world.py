# A list of locations
locations = ['australia', 'grand_canyon', 'maui', 'dollywood', 'iceland']

# print the original list
print("here is the original list")
print(locations)

# use sorted to sort by alphabetical order without changing the list
print("here is the list sorted")
print(sorted(locations))

print("here is the list again, showing that no changes were made")
print(locations)

# print it in reverse order without making changes to the list
locations.reverse()
print(locations)

# now reverse again to bring list back to original order
locations.reverse()
print(locations)

# sort the list from a-z
locations.sort()
print(locations)

#sort from z-a
locations.sort(reverse=True)
print(locations)

# how long is the list?
print(len(locations))
