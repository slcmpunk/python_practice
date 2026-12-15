# Start with your work from ch8_sending_messages. Call function send_message()
# with a copy of the list of messages. After calling the function, print both
# of your lists to show that the original list has retained its messages.

text_messages = ['brb', 'otw', 'thank you']
sent_messages = []

def send_messages(text_messages, sent_messages):
    while text_messages:
        for message in text_messages:
            in_progress = text_messages.pop()
            print(f"Sending {in_progress}...")
            sent_messages.append(in_progress)
    print(f"{text_messages} \n{sent_messages}")

send_messages(text_messages[:], sent_messages)
print(f"\nOriginal lists: \nText messages: {text_messages} \nSent: {sent_messages}")