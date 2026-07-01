from chatbot import ask_question

print("=" * 50)
print("PDF RAG Chatbot")
print("=" * 50)

while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    answer = ask_question(question)

    print("\nAnswer:\n")

    print(answer)