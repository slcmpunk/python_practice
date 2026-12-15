# Write a function called make_album() that builds a dictionary describing a
# music album. The function should take in an artist name and an album title
# and it should return a dictionary containing these two pieces of info. Use
# the function to make three dictionaries representing different albums. 
# Print each return value to show that the dictionaries are storing the album
# info correctly.
# Use None to add an optional parameter to make_album() that allows you to
# store the number of songs on an album. If the calling line includes a value
# for the number of songs, add that value to the album's dictionary. Make at 
# least one new function call that includes the number of songs on an album.

def make_album(artist, title, songs=None):
    """Display album information in a dictionary format"""
    album = {
        'Artist': {artist.title()},
        'Title': {title.title()},
    }
    if songs:
        album['Songs'] = songs
    return print(f"{album}")
make_album('green day', 'dookie')
make_album('nirvana', 'bleach')
make_album('citizen', 'youth')
make_album('citizen', 'calling the dogs', 11)