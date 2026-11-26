from core import AICore
from council import AICouncil


def main():
    core = AICore()
    council = AICouncil()

    print("\n" + "=" * 40)
    print("       AI-CONSOLE")
    print("    MULTI-AGENT SYSTEM")
    print("=" * 40)

    while True:
        print("\n[1] System Status")
        print("[2] Ask AI Council")
        print("[0] Exit")

        choice = input("\nSelect: ").strip()

        if choice == "1":
            print("\n", core.status())

        elif choice == "2":
            question = input("\nYour question: ").strip()

            if not question:
                print("Please enter a question.")
                continue

            results = council.discuss(question)

            print("\n===== COUNCIL RESULTS =====")

            for i, result in enumerate(results, 1):
                print(f"\nAgent {i}: {result}")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
