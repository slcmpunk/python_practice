# Write a program that asks the user how many people are in their party.
# If the answer is more than eight, print a message saying they'll need 
# to wait for a table. Otherwise, report that their table is ready.

party_count = input("How many will be dining with us tonight? ")
party_count = int(party_count)

available_seating = "Right this way..."
wait = "Your estimated wait time is 25 minutes, is there a number we can"
wait += " text you at when your table is ready?"

if party_count <= 8:
    print(available_seating)
else:
    print(wait)