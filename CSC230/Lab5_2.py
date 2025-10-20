#CSC230
#Lab5_2
#drawing rectangle simulator (kinda)

from graphics import *

def main():
    # setup window
    win = GraphWin("Rectangle Info", 400, 400)
    win.setCoords(0.0, 0.0, 10.0, 10.0)

    # message for the user
    instructions = Text(Point(5, 9.5), "Click opposite corners of a rectangle")
    instructions.draw(win)

    # get two clicks
    p1 = win.getMouse()
    p2 = win.getMouse()

    # draw the rectangle
    rect = Rectangle(p1, p2)
    rect.setFill("lightblue")
    rect.draw(win)

    # erase instructions
    instructions.undraw()

    # math
    length = abs(p2.getX() - p1.getX())
    width = abs(p2.getY() - p1.getY())
    perimeter = round(2 * (length + width), 2)
    area = round(length * width, 2)

    # show results in the window on separate lines
    line1 = Text(Point(5, 9.5), "The perimeter is " + str(perimeter))
    line2 = Text(Point(5, 9.0), "The area is " + str(area))
    line1.draw(win)
    line2.draw(win)

    # wait for final click before closing
    win.getMouse()
    win.close()

main()
