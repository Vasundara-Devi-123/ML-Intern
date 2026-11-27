
# Chatbot responses
responses = {
    "hello": "Hello! How are you?",
    "hi": "Hi there! Welcome!",
    "python": "Python is a powerful programming language!",
    "name": "I am your Python chatbot!",
    "help": "Sure! What do you need help with?",
    "thank": "You're welcome!",
    "internship": "Let's learn Python and AI together!",
    "how are you": "I'm doing great! How about you?"
}

# Store conversation history
conversation_history = []

print("Chatbot: Hello! Type 'bye' to exit.")

message_count=0

while True:
    user_message = input("You: ").strip().lower()

    if user_message == "bye":
        print("Chatbot: Goodbye!")
        break

    if not user_message:
        print("Chatbot: Please type something!")
        continue

    # Save user message
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    # Find a matching response
    bot_reply = "Sorry, I don't understand that yet."

    for keyword, reply in responses.items():
        if keyword in user_message:
            bot_reply = reply
            break

    print("Chatbot:", bot_reply)

    # Save chatbot response
    conversation_history.append({
        "role": "bot",
        "content": bot_reply
    })

message_count+=1
print("Total messages:",message_count)

print("\nConversation History:")
for message in conversation_history:
    print(message["role"], ":", message["content"])
