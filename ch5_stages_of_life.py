age = 44
if age < 2:
    print("This person is a baby")
elif age < 4:
    print("This person is a toddler")
elif age < 13:
    print("This person is a kid")
elif age < 20:
    print("This person is a teenager")
elif age >= 65:
    print("This person is an elder")
else:
    print("This person is an adult")

# optimize it
age = 99
if age < 2:
    stage = "a baby"
elif age < 4:
    stage = "a toddler"
elif age < 13:
    stage = "a kid"
elif age < 20:
    stage = "a teenager"
elif age >= 65:
    stage = "an elder"
else:
    stage = "an adult"

print(f"This person is {stage}.")