from agent.graph import build_graph

def chatbot():
    graph = build_graph()

    print("🤖 AI Agent Started")

    user_id = input("Enter User ID (1-10): ")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        result = graph.invoke({
            "input": query,
            "user_id": user_id
        })

        print("Bot:", result["output"])


if __name__ == "__main__":
    chatbot()