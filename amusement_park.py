# the user's age
age = 65

# admission for anyone under 4 is free
if age < 4:
    print("Your admission cost is $0.")
# admission for anyone between 4 and 18 is $25
elif age < 18:
    print("Your admission cost is $25.")
#admission for anyone 18+ is $40
else:
    print("Your admission cost is $40.")

# optimize code above, if you needed to change the output message, you could 
# do so without editing 3 separate print calls

age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age >= 65:
    price = 20

# replaced by above lines, else is a catchall, better to use elif again
#else:
#    price = 40

print(f"Your admission cost is ${price}.")