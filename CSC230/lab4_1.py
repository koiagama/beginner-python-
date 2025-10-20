#CSC23-21
#draw five circles
#lab4_1.py

from graphics import *
def main():
    #display window
    win = GraphWin("five circles!", 400, 400)
    win.setBackground("pink")
    
    #define radius
    radius = 30
    #vertical middle
    center_y = 200
    
    
    #middle circle
    circ_3 = Circle(Point(200, center_y), radius)
    circ_3.setFill("white") #coloring the circles
    circ_3.draw(win) 
    
    #left circles          x-axis
    #             math to move it to the left
    circ_2 = Circle(Point(200 - 2.5*radius, center_y), radius)
    circ_2.setFill("white") #coloring the circles
    circ_2.draw(win)
    circ_1 = Circle(Point(200 - 5*radius, center_y), radius)
    circ_1.setFill("white") #coloring the circles
    circ_1.draw(win)
    
    
    #right circles         x-axis
    #             math to move it to the right
    circ_4 = Circle(Point(200 + 2.5*radius, center_y), radius)
    circ_4.setFill("white") #coloring the circles
    circ_4.draw(win)
    circ_5 = Circle(Point(200 + 5*radius, center_y), radius)
    circ_5.setFill("white") #coloring the circles
    circ_5.draw(win)

    input("press enter to close the window")
    win.close()

main()