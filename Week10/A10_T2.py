########################################################
# Task A10_T2
# Developer Ene Vlad Andrei
# Date 2026-12-05
########################################################
import sys
def readValues(PFilename: str, PValues: list[int]) -> None:
    with open(PFilename, "r") as file:
        for line in file:
            if not line.strip():
                continue
            try:
                value = int(line.strip())
                PValues.append(value)
            except ValueError:
                print(f'Invalid value "{line.strip()}"')
                sys.exit(1)
    return None
def sumOfValues(PValues: list[int]) -> int:
    sum = 0
    for value in PValues:
        sum += value
    print("# --- Sum of numbers --- #")
    print(f"{sum}")
    print("# --- Sum of numbers --- #")
    return sum
def productOfValues(PValues: list[int]) -> int:
    product = 1
    for value in PValues:
        product *= value
    print("# --- Product of numbers --- #")
    print(f"{product}")
    print("# --- Product of numbers --- #")
    return product
def main() -> None:
    Values: list[int] = []
    print("Program starting.")
    Filename = input("Insert filename: ")
    readValues(Filename, Values)
    sumOfValues(Values)
    productOfValues(Values)
    Values.clear()
    print("Program ending.")
    return None
if __name__ == "__main__":
    main()