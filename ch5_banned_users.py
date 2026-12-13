banned_users = ['andrew','caroline','edward','morton' ]
user = 'andrew'
if user.lower() not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")
if user.lower() in banned_users:
    print(f"{user.title()}, you are not permitted to post, you are banned.")
