def chatbot():
    print("🤖 Simple Chatbot: Type 'bye' to end the chat.")
    print("--------------------------------------------")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hi", "hello", "hey"]:
            print("Bot: Hi there! 👋")
        elif user_input in ["how are you", "how are you doing"]:
            print("Bot: I'm just a bot, but I'm doing great! How about you?")
        elif user_input in ["i'm fine", "i am fine", "fine"]:
            print("Bot: That's good to hear! 😊")
        elif user_input in ["what is your name", "who are you"]:
            print("Bot: I'm your friendly chatbot 🤖.")
        elif user_input in ["bye", "goodbye", "exit"]:
            print("Bot: Goodbye! Have a great day! 👋")
            break
        else:
            print("Bot: Sorry, I didn’t understand that. Can you rephrase? 🤔")

# Run the chatbot
if __name__ == "__main__":
    chatbot()