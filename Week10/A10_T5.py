########################################################
# Task A10_T5
# Developer Ene Vlad Andrei
# Date 2026-12-06
########################################################
SYMBOL = "!"
def main():
    print("Program starting.")
    try:
        num = int(input("Insert factorial: "))
    except ValueError:
        print("Invalid input.")
        print("Program ending.")
        return
    if num < 0:
        print("Invalid input.")
    elif num == 0:
        print(f"Factorial {num}" + SYMBOL)
        print(f"{num} = 1")
    else:
        result = recursiveFactorial(num)
        print(f"Factorial {num}" + SYMBOL)
        print(f"{num} = {result}")
    print("Program ending.")
    return None
def recursiveFactorial(PNum: int) -> int:
    if PNum < 0:
        raise RecursionError("Invalid input.")
    if PNum == 0:
        return 1
    if PNum == 1:
        return 1
    return PNum * recursiveFactorial(PNum - 1)
if __name__ == "__main__":
    main()