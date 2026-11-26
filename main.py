from datetime import datetime

APP_NAME = "AI-CONSOLE"
VERSION = "0.1.0"

def show_header():
    print("\n" + "=" * 40)
    print(f"  {APP_NAME} v{VERSION}")
    print("  Personal AI Assistant")
    print("=" * 40)

def assistant():
    show_header()
    print("System initialized successfully!")

    while True:
        print("\n[1] About")
        print("[2] Current Date & Time")
        print("[3] Help")
        print("[0] Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            print("AI-CONSOLE is a multi-agent assistant project.")

        elif choice == "2":
            print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        elif choice == "3":
            print("More AI agents and tools will be added soon.")

        elif choice == "0":
            print("Shutting down AI-CONSOLE...")
            break

        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    assistant()
