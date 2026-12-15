# Start with your program from ch8_album.py. Write a while loop that allows
# users to enter an album's artist and title. Once you have that info, call
# make_album() with the user's input and print the dictionary that's created.
# Be sure to include a quit value in the while loop.

def make_album(artist, title, songs=None):
    """Display album information in a dictionary format"""
    album = {
        'Artist': {artist.title()},
        'Title': {title.title()},
    }
    if songs:
        album['Songs'] = songs
    return print(f"\n{album}")

while True:
    print("\nPlease enter album info(artist, album title, and  # of songs)"
    " \n 'q to quit:   ")
    i_artist = input("What is the artist: ")
    if i_artist == 'q':
        break
    i_album = input("Enter the album name: ")
    if i_album == 'q':
        break
    i_songs = input("Enter the number of songs(optional): ")
    if i_songs == 'q':
        break
    
    make_album(i_artist, i_album, i_songs)
