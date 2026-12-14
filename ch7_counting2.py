# Use 'continue' to return to the beginning of the loop based on result of test

# Start our count at 0
current_number = 0

# the while loop starts because we initalized the program at a number < 10:
while current_number < 10:
    # increase that by +1:
    current_number += 1
    # if current_number is divisable by 2 with no remainder jump to beginning:
    if current_number % 2 == 0:
        continue
    # print the current number (it will always be odd)
    print(current_number)