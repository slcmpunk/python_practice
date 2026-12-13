teas = {
    'black tea': "brew 4 mins with boiling water",
    'green tea': "brew 3 mins water just under boiling",
    'white tea': "brew 2 mins, water temp 180",
}

for k, v in teas.items():
    print(f"Instructions for brewing {k}: ")
    print(f"\t{v}\n")

