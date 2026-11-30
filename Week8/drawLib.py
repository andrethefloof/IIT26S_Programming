import math
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle
def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    leftedge = input("- Left edge position: ")
    topedge = input("- Top edge position: ")
    sidelength = input("- Side length: ")
    fillcolor = input("- Fill color: ")
    strokecolor = input("- Stroke color: ")
    print()
    PDwg.add(Rect(insert=(leftedge, topedge), size=(sidelength, sidelength), fill=fillcolor, stroke=strokecolor)) 
    return None
def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    centerx = input("- Center x coord: ")
    centery = input("- Center y coord: ")
    radiusvalue = input("- Radius: ")
    fillcolor = input("- Fill color: ")
    strokecolor = input("- Stroke color: ")
    print()
    PDwg.add(Circle(center=(centerx, centery), r=radiusvalue, fill=fillcolor, stroke=strokecolor)) 
    return None
def drawHexagon(PDwg: Drawing) -> None:
    print("Insert hexagon details:")
    centerx = input("- Middle point X: ")
    centery = input("- Middle point Y: ")
    apothem = input("- Apothem length: ")
    fillcolor = input("- Insert fill: ")
    strokecolor = input("- Insert stroke: ")
    print()
    points = []
    circumradius = float(apothem) / math.cos(math.radians(30))
    for i in range(6):
        angle = math.radians(-60 + i * 60)
        x = round(float(centerx) + circumradius * math.cos(angle))
        y = round(float(centery) + circumradius * math.sin(angle))
        points.append((x, y))
    PDwg.add(PDwg.polygon(points=points, fill=fillcolor, stroke=strokecolor))
    return None
def saveSvg(PDwg: Drawing, filename=None) -> None:
    if filename is not None:
        PDwg.saveas(filename, pretty=False, indent=2)
        return None
    filename = input("Insert filename: ")
    print(f'Saving file to "{filename}"')
    proceed = input("Proceed (y/n)?: ")
    if proceed == "y" or proceed == "Y":
        PDwg.saveas(filename, pretty=False, indent=2)
        print("Vector saved successfully!")
        print()
    elif proceed == "n" or proceed == "N":
        print("Vector not saved.")
        print()
    else:
        print("Unknown option. Vector not saved.")
        print()
    return None