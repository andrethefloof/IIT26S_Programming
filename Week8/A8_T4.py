import datetime
MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
)
WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)
def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ")
    inputchoice(filename)
    return None
def optionmenu() -> None:
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")
    return None
def inputchoice(filename: str) -> str:
    while True:
        optionmenu()
        choice = input("Your choice: ")
        if choice == "1":
            year = int(input("Insert year: "))
            timestamps = []
            readTimestamps(filename, timestamps)
            amount = calculateYears(year, timestamps)
            print(f"Amount of timestamps during year '{year}' is {amount}")
            print()
        elif choice == "2":
            month = input("Insert month: ")
            timestamps = []
            readTimestamps(filename, timestamps)
            amount = calculateMonths(month, timestamps)
            print(f"Amount of timestamps during month '{month}' is {amount}")
            print()
        elif choice == "3":
            weekday = input("Insert weekday: ")
            timestamps = []
            readTimestamps(filename, timestamps)
            amount = calculateWeekdays(weekday, timestamps)
            print(f"Amount of timestamps during weekday '{weekday}' is {amount}")
            print()
        elif choice == "0":
            print("Exiting program.\n")
            print("Program ending.")
            break
        else:
            print("Invalid choice. Please try again.")
            print()
def readTimestamps(PFilename: str, PTimestamps: list[datetime.datetime]) -> None:
    with open(PFilename, "r") as file:
        for line in file:
            line = line.strip()
            if line:
                timestamp = datetime.datetime.fromisoformat(line)
                PTimestamps.append(timestamp)
def calculateYears(PYear: int, PTimestamps: list[datetime.datetime]) -> int:
    return sum(1 for timestamp in PTimestamps if timestamp.year == PYear)
def calculateMonths(PMonth: str, PTimestamps: list[datetime.datetime]) -> int:
    month_index = MONTHS.index(PMonth) + 1
    return sum(1 for timestamp in PTimestamps if timestamp.month == month_index)
def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime.datetime]) -> int:
    weekday_index = WEEKDAYS.index(PWeekday)
    return sum(1 for timestamp in PTimestamps if timestamp.weekday() == weekday_index)
if __name__ == "__main__":
    main()