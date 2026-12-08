########################################################
# Task A10_T7
# Developer Ene Vlad Andrei
# Date 2026-12-08
########################################################
import random
random.seed(1234)
def layMines(PMineField: list[list[int]], PMines: int):
    rows = len(PMineField)
    if rows == 0:
        return None
    columns = len(PMineField[0])
    if columns == 0:
        return None
    mine = min (PMines, rows * columns)
    while mine > 0:
        row = random.randint(0, rows - 1)
        col = random.randint(0, columns - 1)
        if PMineField[row][col] != 9:
            PMineField[row][col] = 9
            mine -= 1
    return None
def calculateNearbys(PMineField: list[list[int]]) -> None:
    rows = len(PMineField)
    if rows == 0:
        return None
    columns = len(PMineField[0])
    if columns == 0:
        return None
    for i in range(rows):
        for j in range(columns):
            if PMineField[i][j] == 9:
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        if 0 <= i + di < rows and 0 <= j + dj < columns and PMineField[i + di][j + dj] != 9:
                            PMineField[i + di][j + dj] += 1
    return None
def generateMinefield(
        PMineField: list[list[int]],
        PRows: int,
        PCols: int,
        PMines: int) -> None:
    PMineField.clear()
    for i in range(PRows):
        PMineField.append([])
        for _ in range(PCols):
            PMineField[i].append(0)
    layMines(PMineField, PMines)
    calculateNearbys(PMineField)
    return None
def menu_options() -> None:
    print("Options:")
    print("1 - Generate minesweeper board")
    print("2 - Show generated board")
    print("3 - Save generated board")
    print("0 - Exit")
def user_input():
    minefield: list[list[int]] = []
    while True:
        menu_options()
        choice = input("Your choice: ")
        if choice == "1":
            rows = int(input("Insert rows: "))
            cols = int(input("Insert columns: "))
            mines = int(input("Insert mines: "))
            generateMinefield(minefield, rows, cols, mines)
            print()
        elif choice == "2":
            for row in minefield:
                print("[{}]".format(", ".join(str(cell) for cell in row)))
            print()
        elif choice == "3":
            filename = input("Insert filename: ")
            save_to_file(minefield, filename)
            print()
        elif choice == "0":
            print("Exiting program.\n")
            break
        else:
            print("Unknown option. Try again!")
            print()
def save_to_file(PMineField: list[list[int]], filename: str) -> None:
    with open(filename, "w", encoding="UTF-8") as file:
        for row in PMineField:
            file.write("[{}] ".format(", ".join(str(cell) for cell in row)) + "\n")
def main() -> None:
    print("Program starting.")
    user_input()
    print("Program ending.")
    return None
if __name__ == "__main__":
    main()