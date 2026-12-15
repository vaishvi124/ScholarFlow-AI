from rag.vector_store import load_or_create_index
from rag.conversation import ConversationalRAG


file_path = input("Enter PDF path: ").strip()

index, chunks = load_or_create_index(file_path)

mentor = ConversationalRAG(chunks, index)

print("\nConversational RAG is ready!")
print("Type 'exit' to stop.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        break

    if not question:
        continue

    print("\nMentor is thinking...\n")

    answer = mentor.ask(question)

    print(answer)