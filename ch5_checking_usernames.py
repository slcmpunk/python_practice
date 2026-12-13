print("Choose a unique username for your account, note usernames are case insensive:")

# list of users creating accounts:
new_users = ['lisa', 'apu', 'ned', 'smithers', 'Carl']

# list of current usernames for the webserver
current_users = ['ned', 'lenny', 'CARL', 'barney', 'homer', 'bart']

# make search case insensitive 
lc_new_users = [name.lower() for name in new_users]
lc_current_users = [name.lower() for name in current_users]

# search for matches in the current_users list, warn if a match is found
for user in lc_new_users:    
    if user not in lc_current_users:
        print(f"username {user} available!")
    else:
        print(f"The username {user} is already taken, please choose another")

