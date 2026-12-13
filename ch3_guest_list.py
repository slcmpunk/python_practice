# make a list of guests
guests = ['mario', 'luigi', 'peach', 'bowser', 'toad']

# invite each guest to a dinner
print(f"Hello {guests[0].title()}, you are invited to a dinner at 7.")
print(f"Hello {guests[1].title()}, you are invited to a dinner at 7.")
print(f"Hello {guests[2].title()}, you are invited to a dinner at 7.")
# print(f"Hello {guests[3].title()}, you are invited to a dinner at 7.")
print(f"Hello {guests[4].title()}, you are invited to a dinner at 7.")

# bowser is not invited
guests.remove('bowser')
print(f"\n\nWait, {'bowser'.title()} is a bad guy, so he is not invited.")


print(f"\n\t Hello {guests[0].title()}, you are invited to a dinner at 7, don't tell {'bowser'.title()}.")
print(f"\n\t Hello {guests[1].title()}, you are invited to a dinner at 7, don't tell {'bowser'.title()}.")
print(f"\n\t Hello {guests[2].title()}, you are invited to a dinner at 7, don't tell {'bowser'.title()}.")
print(f"\n\t Hello {guests[3].title()}, you are invited to a dinner at 7, don't tell {'bowser'.title()}.")

