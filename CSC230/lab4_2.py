#CSC230-21
#Archery target drawing
#Lab4_2

from graphics import *
def main():
    win = GraphWin("Archery Target Board!", 400, 400)
    win.setBackground("gray")
    #center point of all circles 
    #easier to tweak everything with this
    center_x = 200
    center_y = 200
#RADIUS WILL BE ADJUSTED - there is no pattern 
#in the radius's. Decreased/Increased for sizing 
#purposes only
    #white circle part - the biggest!
    circ_1 = Circle(Point(center_x, center_y), 123)
    circ_1.draw(win)
    circ_1.setFill("white")
    
    #black circle 
    circ_2 = Circle(Point(center_x, center_y), 100)
    circ_2.draw(win)
    circ_2.setFill("black")

    #blue circle
    circ_3 = Circle(Point(center_x, center_y), 75)
    circ_3.draw(win)
    circ_3.setFill("blue")

    #red circle
    circ_4 = Circle(Point(center_x, center_y), 55)
    circ_4.draw(win)
    circ_4.setFill("red")

    # yellow circle - has to be the smallest 
    circ_5 = Circle(Point(center_x, center_y), 25)
    circ_5.draw(win)
    circ_5.setFill("yellow")

    #to close window 
    input("press enter to close the window")
    win.close()
main()