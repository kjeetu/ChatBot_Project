from ollama import chat

print("Chatbot Started")
print("Type 'exit' to quit\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    response = chat(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("\nAssistant:")
    print(response.message.content)
    print()