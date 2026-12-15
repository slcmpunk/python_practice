# Make a list containing a series of short text messages. Pass the list to 
# a function called show_messages(), which prints each text message.
def show_messages(messages):
    for message in messages:
        print(f"{message}")

text_messages = ['brb', 'otw', 'thank you']

show_messages(text_messages)