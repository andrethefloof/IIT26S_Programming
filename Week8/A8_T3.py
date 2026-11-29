def main():
    print("Program starting.")
    inputchoice()
    return None
def optionmenu():
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")
    return None
def inputchoice():
    while True:
        optionmenu()
        choice = input("Your choice: ")
        if choice == "1":
            filename = input("Insert filename: ")
            print()
        elif choice == "2":
            values = readvalues(filename)
            print(f"Amount of values {len(values)}")
            print()
        elif choice == "3":
            values = readvalues(filename)
            print(f"Sum of values {sum(values):.1f}")
            print()
        elif choice == "4":
            values = readvalues(filename)
            average = sum(values) / len(values)
            print(f"Average of values {average:.1f}")
            print()
        elif choice == "0":
            print("Exiting program.\n")
            print("Program ending.")
            break
        else:
            print("Invalid choice. Please try again.")
            print()
def readvalues(filename: str) -> list[float]:
    with open(filename, "r") as val:
        values = [float(line.strip()) for line in val if line.strip()]
    return values
if __name__ == "__main__":
    main()