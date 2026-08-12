def check_even_odd():
    print("\n🔢 EVEN / ODD CHECKER")

    try:
        number = int(input("Enter a number: "))

        if number % 2 == 0:
            print(f"🤖 {number} is an EVEN number.")
        else:
            print(f"🤖 {number} is an ODD number.")

    except ValueError:
        print("❌ Please enter a valid integer.")


def check_prime():
    print("\n🔍 PRIME NUMBER CHECKER")

    try:
        number = int(input("Enter a number: "))

        if number < 2:
            print(f"🤖 {number} is NOT a prime number.")
            return

        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                print(f"🤖 {number} is NOT a prime number.")
                return

        print(f"🤖 {number} is a PRIME number.")

    except ValueError:
        print("❌ Please enter a valid integer.")


# 🤖 Simple AI Agent
def ai_agent():
    print("\n🤖 Welcome to the Number AI Agent!")

    while True:
        print("\nWhat would you like me to do?")
        print("1. Check Even / Odd")
        print("2. Check Prime")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_even_odd()

        elif choice == "2":
            check_prime()

        elif choice == "3":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")


# Run the AI Agent
ai_agent()