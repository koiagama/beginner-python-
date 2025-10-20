# Assignment 2
# CSC230 - 21
# intersection of a circle
# Final draft of code 
from graphics import *
# easier to use for me + the formula given requires sqrt 
import math

def main():
    print("This program will compute the intersection of a")
    print("circle and a horizontal line!")

    # get user input
    r = float(input("What is the radius of the circle?: "))
    y = float(input("What is the y-intercept?: "))

    # make window
    win = GraphWin("Intersection of a Circle!", 400, 400)
    win.setBackground("pink")
    win.setCoords(-10, -10, 10, 10)

# check if the line touches the circle
    # if the value of y is greater than r 
    if abs(y) > r:
        print("No intersection! The line is outside the circle.")
    # if the value of y is less than or equal to r 
    if abs(y) <= r:
        # do the math only if the line hits the circle
        x1 = math.sqrt(r**2 - y**2)
        x2 = -math.sqrt(r**2 - y**2)

        # draw the circle
        circle = Circle(Point(0, 0), r)
        circle.draw(win)

        # draw the horizontal line
        line = Line(Point(-10, y), Point(10, y))
        line.draw(win)

        # draw intersection points
        p1 = Circle(Point(x1, y), 0.25)
        p1.setFill("red")
        p1.draw(win)

        p2 = Circle(Point(x2, y), 0.25)
        p2.setFill("red")
        p2.draw(win)

        print("X values of point of intersection are:", x1, "and", x2)

    input("Tap Enter to close window...")
    win.close()

main()
