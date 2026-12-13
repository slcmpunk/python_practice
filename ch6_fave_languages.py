favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

language = favorite_languages['sarah'].title()
print(f"Sarah's favorite language is {language}.")

# loop over each key value indict and print storing the keys in variable name
# and storing values in variable languages, then print the k+v in a message:
for name, language in favorite_languages.items():
    print(f"{name.title()}'s fave language is {language.title()}.")

# print the names of the people who took the poll:
for name in favorite_languages.keys():
    print(name.title())

# note: don't have to use method keys(), dict loops default to keys:
print("\nHere we drop the keys method in our loop, the output is the same:")

for name in favorite_languages:
    print(name.title())

# now if a name matches one of our friends, include a special message:
print("\nNow to try some shout outs: ")

friends = ['phil', 'sarah']
for name in favorite_languages:
    print(f"\nHi {name.title()}.")

    if name in friends:
        language = favorite_languages[name].title()
        print(f"\n{name.title()}, I see you love {language}!")

if 'erin' not in favorite_languages.keys():
    print("\nErin, please take our poll!")

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll! ")


print("The following languages have been mentioned:")
for language in set(favorite_languages.values()):
    print(language.title())


