my_foods = ['pizza', 'falafel', 'carrot cake']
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

print(f"The first three items in my list are: {my_foods[:3]}")
print(f"The middle 2 from my list are: {my_foods[1:3]}")
print(f"The last 3 from Vincent's list are: {vincent_foods[-3:]}")

