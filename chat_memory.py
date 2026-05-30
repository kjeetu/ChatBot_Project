from ollama import chat

messages = []

print("Chatbot Started")
print("Type 'exit' to quit\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    response = chat(
        model="qwen3:8b",
        messages=messages
    )

    answer = response.message.content

    messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    print("\nAssistant:")
    print(answer)
    print()
    print("Chat History:")
    for msg in messages:
        print(f"{msg['role'].capitalize()}: {msg['content']}")
    print("-----------------------------\n")