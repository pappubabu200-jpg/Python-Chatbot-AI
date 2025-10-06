def chatbot_response(user_input):
    return f"Dummy response for: {user_input}"

def main():
    print("Python Chatbot AI Project Running!")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting chatbot. Bye!")
            break
        response = chatbot_response(user_input)
        print("Bot:", response)

if __name__ == "__main__":
    main()