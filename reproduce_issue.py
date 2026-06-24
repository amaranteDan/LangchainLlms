import sys
import traceback
from agent_setup import agent, Context

def reproduction():
    try:
        print("Invoking agent with query to trigger search_local_docs...")
        config = {"configurable": {"thread_id": "reproduction_session"}}
        # Simulating the request from server.py
        response = agent.invoke(
            {"messages": [{"role": "user", "content": "Find information about OSIPTEL in the local documentation."}]},
            config=config,
            context=Context(user_id="web_user")
        )
        print("Agent response:", response)
    except Exception:
        print("\n!!! EXCEPTION CAUGHT !!!\n")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    reproduction()
