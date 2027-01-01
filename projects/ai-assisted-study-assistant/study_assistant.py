
print("===== STUDY ASSISTANT =====")

while True:
    print("\n1. Learn Python")
    print("2. Learn HTML")
    print("3. Learn AI")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nPython is a programming language.")
        print("It is used in automation, websites and AI.")

    elif choice == "2":
        print("\nHTML is used to create web pages.")
        print("It provides the structure of a website.")

    elif choice == "3":
        print("\nAI stands for Artificial Intelligence.")
        print("It helps computers perform intelligent tasks.")

    elif choice == "4":
        print("\nThank you! Happy learning.")
        break

    else:
        print("Invalid choice. Try again.")
