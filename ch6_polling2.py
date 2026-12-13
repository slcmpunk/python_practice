favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

should_take_poll = ['eric', 'sarah', 'jill', 'jen']

for person in should_take_poll:
        if person not in favorite_languages:
                print(f"{person.title()}, you should take our poll!")
        else:
                print(f"Thank you {person.title()} for responding!")

    
    