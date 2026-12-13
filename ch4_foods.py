my_foods = ['sweet chicken', 'ground beef', 'my muffins']
vincent_foods = my_foods[:]

print("My fave foods are:")
print(my_foods)

print("\nVincen'ts fave foods are:")
print(vincent_foods)

my_foods.append('deviled eggs')
vincent_foods.append('pad thai')

print("My fave foods are:")
print(my_foods)

print("Vincent's fave foods are:")
print(vincent_foods)

# section 4-12
print("these are vincent's fave foods: ")
for i in vincent_foods:
    print(i)
print("these are my fave foods:")
for z in my_foods:
    print(z)