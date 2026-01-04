from agent import TheAgent


agent = TheAgent()
leave_texts = ["quit", "exit"]

while(1):
    user_message = input("User:")
    if user_message.lower() in leave_texts:
        print("See you soon!")
        exit(0)
    response = agent.new_user_message(user_message)
    print(f"Agent:{response}")