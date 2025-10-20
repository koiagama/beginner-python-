
from graphics import*
def window():
    win = GraphWin("Light Circle", 400, 400)
    win.setBackground("light blue")

def main():
    window()
    yc = Circle(Point(200, 200), 50)
    yc.setFill("yellow")
    yc.setOutline("yellow")
    yc.draw(win)

    input("press <enter> to exit out!")

main()