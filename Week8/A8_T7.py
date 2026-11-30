from svgwrite import Drawing
from drawLib import drawSquare, drawCircle,drawHexagon, saveSvg
def menu() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Draw hexagon")
    print("4 - Save svg")
    print("0 - Exit")
    return None
def menuchoices(Dwg: Drawing) -> None:
    while True:
        menu()
        choice = input("Your choice: ")
        if choice == "1":
            drawSquare(Dwg)
        elif choice == "2":
            drawCircle(Dwg)
        elif choice == "3":
            drawHexagon(Dwg)
        elif choice == "4":
            saveSvg(Dwg)
        elif choice == "0":
            print("Exiting program.\n")
            print("Program ending.")
            break
        else:
            print("Invalid choice. Please try again.")
def main() -> None:
    print("Program starting.")
    Dwg = Drawing()
    menuchoices(Dwg)
    return None
if __name__ == "__main__":
    main()