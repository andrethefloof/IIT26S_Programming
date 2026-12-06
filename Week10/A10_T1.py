########################################################
# Task A10_T1
# Developer Ene Vlad Andrei
# Date 2026-12-05
########################################################
SEPARATOR = ", "
def main():
    print("Program starting.")
    filereading()
    print("Program ending.")
    return None
def filereading():
    filename = input("Insert filename: ")
    try:
        with open(filename, "r") as file:
            lines = [line.rstrip("\r\n") for line in file if line.strip()]
            print("# --- Vertically --- #")
            print("\n".join(lines))
            print("# --- Vertically --- #")
            print("# --- Horizontally --- #")
            print(SEPARATOR.join(lines))
            print("# --- Horizontally --- #")
    except FileNotFoundError:
        print("Error!")
if __name__ == "__main__":
    main()
