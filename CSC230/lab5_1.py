##CSC23-21
#interactive squares!
#lab5_1.py

from graphics import *

def main():
    # setup window
    win = GraphWin("Interactive Squares!", 400, 400)
    win.setCoords(0.0, 0.0, 4.0, 4.0)
    win.setBackground("grey")

    # first square 
    p1 = win.getMouse()
    square1 = Rectangle(Point(p1.getX()-0.5, p1.getY()-0.5), Point(p1.getX()+0.5, p1.getY()+0.5))
    # pink
    square1.setFill("blue")
    square1.draw(win)

    # second square
    p2 = win.getMouse()
    square2 = Rectangle(Point(p2.getX()-0.5, p2.getY()-0.5), Point(p2.getX()+0.5, p2.getY()+0.5))
    # pink
    square2.setFill(color_rgb(255, 102, 178))  
    square2.draw(win)

    # third square
    p3 = win.getMouse()
    square3 = Rectangle(Point(p3.getX()-0.5, p3.getY()-0.5), Point(p3.getX()+0.5, p3.getY()+0.5))
     # cyan
    square3.setFill(color_rgb(102, 255, 255))  
    square3.draw(win)

    # fourth square
    p4 = win.getMouse()
    square4 = Rectangle(Point(p4.getX()-0.5, p4.getY()-0.5), Point(p4.getX()+0.5, p4.getY()+0.5))
      # orange
    square4.setFill(color_rgb(255, 178, 102))  
    square4.draw(win)

    # fifth square
    p5 = win.getMouse()
    square5 = Rectangle(Point(p5.getX()-0.5, p5.getY()-0.5), Point(p5.getX()+0.5, p5.getY()+0.5))
    # purple
    square5.setFill(color_rgb(178, 102, 255))  
    square5.draw(win)

    # sixth square
    p6 = win.getMouse()
    square6 = Rectangle(Point(p6.getX()-0.5, p6.getY()-0.5), Point(p6.getX()+0.5, p6.getY()+0.5))
    # green
    square6.setFill(color_rgb(102, 255, 102))  
    square6.draw(win)

    # after 6 squares, say 'click again to quit'
    message = Text(Point(2, 3.8), "Click again to quit.")
    message.draw(win)

    # closing!!
    win.getMouse()
    win.close()

main()
