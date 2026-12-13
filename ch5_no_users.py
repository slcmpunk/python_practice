# a list of usernames: 
usernames = ['bob', 'mary', 'phil', 'admin', 'paul', 'lisa', 'midge', 'oakley', 'rubert']
# usernames = []

if usernames:
# read the list, and at each item in the list
    for username in usernames:
# print a special greeting if user is admin
        if username != 'admin':
            print(f"Hello {username.title()}, thank you for logging in again.")
# print a greeting for each user
        else:
            print(f"Hello {username}, would you like to see a status report?")
else:
    print("We need to find some users!")
