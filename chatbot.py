from datetime import datetime


def display_banner():
    print("=" * 50)
    print("        WELCOME TO PYTHON CHATBOT")
    print("=" * 50)
    print("Type 'help' to see available commands.")
    print("Type 'bye' to exit.\n")


def chatbot():
    display_banner()

    while True:
        try:
            user_input = input("You: ").strip().lower()

            # Greetings
            if user_input in ["hello", "hi", "hey", "good morning", "good afternoon"]:
                print("Bot: Hi! How can I help you?")

            # Status
            elif user_input in ["how are you", "how are you doing", "how do you do"]:
                print("Bot: I'm fine, thanks for asking.")

            # Name
            elif user_input in ["what is your name", "your name", "who are you"]:
                print("Bot: My name is Python ChatBot.")

            # Creator
            elif user_input in ["who created you", "who made you", "who developed you"]:
                print("Bot: I was created by Kataru Poluraju using Python.")

            # Features
            elif user_input in ["what can you do", "your features", "help me"]:
                print("Bot: I can answer simple predefined questions.")

            # Skills
            elif user_input in ["skills", "what are your skills"]:
                print("Bot: I can respond to greetings, basic questions, date, time, and help commands.")

            # Date
            elif user_input in ["date", "today's date", "current date"]:
                print("Bot:", datetime.now().strftime("%d-%m-%Y"))

            # Time
            elif user_input in ["time", "current time", "what time is it"]:
                print("Bot:", datetime.now().strftime("%H:%M:%S"))

            # Help Menu
            elif user_input == "help":
                print("\nAvailable Commands:")
                print("- hello / hi / hey")
                print("- how are you")
                print("- what is your name")
                print("- who created you")
                print("- what can you do")
                print("- skills")
                print("- date")
                print("- time")
                print("- bye / exit / quit\n")

            # Exit
            elif user_input in ["bye", "goodbye", "exit", "quit"]:
                print("Bot: Goodbye! Have a nice day.")
                break

            # Unknown Input
            else:
                print("Bot: Sorry, I don't understand that.")

        except KeyboardInterrupt:
            print("\nBot: Chat ended by user.")
            break

        except Exception as error:
            print(f"An error occurred: {error}")


if __name__ == "__main__":
    chatbot()