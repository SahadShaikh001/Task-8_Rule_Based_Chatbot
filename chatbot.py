
print("🤖 Hello! I'm ChatBuddy — your virtual assistant.")
print("Type 'bye' to end the chat.\n")

while True:
    user_input = input("You: ").lower().strip()

    # Exit condition
    if user_input in ["bye", "exit", "quit"]:
        print("ChatBuddy: Goodbye! Have a great day 😊")
        break

    # Greetings
    elif user_input in ["hi", "hello", "hey"]:
        print("ChatBuddy: Hello there! How can I help you today?")

    # About the bot
    elif "who are you" in user_input:
        print("ChatBuddy: I'm a simple rule-based chatbot built using Python if-else logic!")

    # Asking for name
    elif "your name" in user_input:
        print("ChatBuddy: I'm ChatBuddy! What's your name?")

    # Responding to user's name
    elif "my name is" in user_input:
        name = user_input.replace("my name is", "").strip().capitalize()
        print(f"ChatBuddy: Nice to meet you, {name}! 😊")

    # Asking about wellbeing
    elif "how are you" in user_input:
        print("ChatBuddy: I'm doing great, thank you for asking! How about you?")

    elif user_input in ["i am fine", "i am good", "fine", "good"]:
        print("ChatBuddy: Glad to hear that! What would you like to talk about?")

    # General topics
    elif "time" in user_input:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"ChatBuddy: The current time is {current_time}")

    elif "date" in user_input:
        from datetime import date
        today = date.today().strftime("%B %d, %Y")
        print(f"ChatBuddy: Today’s date is {today}")

    elif "weather" in user_input:
        print("ChatBuddy: I'm not connected to the internet yet, but I hope the weather is nice where you are!")

    elif "joke" in user_input:
        print("ChatBuddy: Why do programmers prefer dark mode? Because light attracts bugs! 🐞")

    # Default fallback
    else:
        print("ChatBuddy: I'm not sure I understand. Can you rephrase that?")
