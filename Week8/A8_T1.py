import time
def main():
    print("Program starting.")
    inputchoice()
    return None
def optionmenu():
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")
    return None
def inputchoice():
    duration = None
    while True:
        optionmenu()
        choice = input("Your choice: ")
        if choice == "1":
            duration = set_pause_duration()
            print()
        elif choice == "2":
            activate_pause(duration)
            print()
        elif choice == "0":
            print("Exiting program.\n")
            print("Program ending.")
            break
        else:
            print("Invalid choice. Please try again.")
def set_pause_duration():
    duration = float(input("Insert pause duration (s): "))
    return duration
def activate_pause(duration):
    print(f"Pausing for {duration} seconds.")
    time.sleep(duration)
    print("Unpaused.")
if __name__ == "__main__":
    main()