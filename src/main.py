from langgraph.checkpoint.memory import MemorySaver

from app.graph import build_graph

def main():
    app=build_graph()
    
    thread_id = "chat"
    
    while True:
        user_message = input("Enter your message: ")
        
        if user_message.lower() in ["sair", "exit", "quit", "q"]:
            break
            
        result = app.invoke({
            "messages": [("user", user_message)]
        },
        config = {
            "configurable":{"thread_id": thread_id}
        })
        
        print("\nBot:",result["messages"][-1].content,"\n")
if __name__ == "__main__":
    main()