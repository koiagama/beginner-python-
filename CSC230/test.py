from graphics import *
def main():
    win = GraphWin("shape", 200, 200) #name of folder + size of window/ 200,200 Widith x Height
    input("Press the Enter key to exit!") #exit out of window
    win.setBackground("white") #window set background to a different color
    center = Point(100, 100) #understanding where the point of the graph is at
    circ = Circle(center, 20) #cicle location
    circ.setFill('pink') #inside color of the circle
    circ.draw(win) #prgroam will draw it
    label = Text(center, "white circle") #text box
    label.draw(win) #displaying text box
    rect = Rectangle(Point(30, 30)), Point(70, 70) #location of the rectangle
    rect.draw(win) #drawing rectangle

main()