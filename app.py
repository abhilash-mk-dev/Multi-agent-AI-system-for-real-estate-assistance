

from orchestrator.orchestrator import orchestrate

if __name__ == "__main__":
    print("🏠 Bengaluru House Price Assistant")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        output = orchestrate(user_input)

        print("\nAssistant Output:")
        print(output)
        print()
