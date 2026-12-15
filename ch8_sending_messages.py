# Start with a copy of your program ch8_message.py. Write a function called
# send_messages() that prints each text message and moves each message to a
# new list called sent_messages as it's printed. After calling the function,
# print both of your lists to make sure the messages were moved correctly.

text_messages = ['brb', 'otw', 'thank you']
sent_messages = []

def show_messages(text_messages):
    for message in text_messages:
        print(f"{message}")


def send_messages(text_messages, sent_messages):
    while text_messages:
        for message in text_messages:
            in_progress = text_messages.pop()
            print(f"Sending {in_progress}...")
            sent_messages.append(in_progress)
    print(f"{text_messages} \n{sent_messages}")

show_messages(text_messages)
send_messages(text_messages, sent_messages)