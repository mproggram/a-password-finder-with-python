import os
import random
import time
import sys

chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789`~!@#$%^&*()_+-={}[]|;:',./<>?"

GREEN = "\033[1;32m"
RESET = "\033[0m"


def generate(target):
    current = list(chars[0] * len(target))
    attempts = 0

    start_time = time.perf_counter()

    for i in range(len(target)):
        for char in chars:
            current[i] = char
            attempts += 1

            output = ""

            for j in range(len(current)):
                if j <= i and current[j] == target[j]:
                    output += GREEN + current[j] + RESET
                else:
                    output += current[j]

            print("\rTrying: " + output, end="", flush=True)

            time.sleep(0.001)

            if current[i] == target[i]:
                break

    end_time = time.perf_counter()
    elapsed = end_time - start_time

    print(f"\nAttempts: {attempts:,}")
    print(f"Time taken: {elapsed:.4f} seconds")




def main():
    os.system('cls')  # Windows
    while True:
        os.system('cls')

        print("===== PASSWORD FINDER =====")
        print("1. Generate random password")
        print("2. Enter custom password")
        print("3. Exit")

        option = input("\nChoose option: ")

        if option == '3':
            print("\nGoodbye!")
            break

        elif option == '1':
            try:
                length = int(input("Enter length: "))
            except ValueError:
                print("Invalid length!")
                input("\nPress Enter to continue...")
                continue

            if length < 1 or length > 100:
                print("Invalid length!")
                input("\nPress Enter to continue...")
                continue

            password = "".join(
                random.choice(chars) for _ in range(length)
            )

        elif option == '2':
            password = input("Enter your password: ")

            if not password or any(c not in chars for c in password):
                print("Invalid password! Unsupported characters.")
                input("\nPress Enter to continue...")
                continue

            if len(password) > 100:
                print("Password is too long!")
                input("\nPress Enter to continue...")
                continue

        else:
            print("Invalid option!")
            input("\nPress Enter to continue...")
            continue

        print("\n")
        generate(password)

        input("\n\nPress Enter to return to menu...")

if __name__ == "__main__":
    main()
