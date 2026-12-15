# Start with a copy of ch8_user_profile.py. Build a profile for yourself by
# calling build_profile() using your first an dlast names and three other
# key-value pairs that describe you.

def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile('rubert', 'jackson',
                             location='couch',
                             field='companion',
                             fave_treat='pumpkin')
print(user_profile)