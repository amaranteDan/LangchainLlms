from agent_setup import agent, Context

# Interactive Chat Loop
print("Chat with the Python expert! Type 'exit' to quit.")
config = {"configurable": {"thread_id": "interactive_session"}}

while True:
    user_input = input("User: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    try:
        response = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},
            config=config,
            context=Context(user_id="1")
        )
        res = response['structured_response']
        print(f"Assistant: {res.answer}\nSample:\n{res.code_sample}")
    except Exception as e:
        print(f"An error occurred: {e}")