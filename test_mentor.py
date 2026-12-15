from agents.mentor import mentor_agent

file_path = input("Enter PDF file path: ").strip()

print("\nResearch Mentor is reading your paper...")
print("Type 'exit' to end the session.\n")

mentor_agent(file_path)