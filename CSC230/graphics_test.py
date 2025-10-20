#python

from graphics import* 
def main():
    win = GraphWin("test")
# Point(50,50) = X and Y axis
# , 20) = radius
    shape = Circle(Point(50,50), 20)
    shape.setOutline("pink")
    shape.setFill("pink")
    shape.draw(win)
# allows you to move the pink dot !
    for i in range(10):
        p = win.getMouse()
        c = shape.getCenter()
# calculate the distance everytime you move the dot;
# makes it so that it goes to where you click it at
        dx = p.getX() - c.getX()
        dy = p.getY() - c.getY()
        shape.move(dx, dy)
#what ends the program after the loop
    win.close()
main()