#Practice in class
#graph chart

from graphics import *
def main(): 
    print("this program plots the growth of a ten year investment")
    
    #user input
    principal = float(input("enter the intial principal: "))
    apr = float(input("enter the anaylized interest rate: "))
    
    #the graph window
    win = GraphWin("Growth investment chart", 320, 240)
    win.setBackground("gray")
    win.setCoords(-1.75, -200, 11.5, 10400)
    #the "-1" is to make space for the text box
    #gap between text box and graph
    Text(Point(-1, 0), '0.0k').draw(win)
    Text(Point(-1, 2500), '2.5k' ).draw(win)
    Text(Point(-1, 5000), '5.0k').draw(win)
    Text(Point(-1, 7500), '7.5k').draw(win)
    Text(Point(-1, 10000), '10.0k').draw(win)

    #bar for inital principal
    bar = Rectangle(Point(0,0), Point(1, principal))
    bar.setFill("pink")
    bar.setWidth(2)
    bar.draw(win)

    #bar for each subsequent year + math portion !
    for year in range (1, 11):
        principal = principal * (1 + apr)
        bar = Rectangle(Point(year, 0), Point(year + 1, principal))
        bar.setFill("pink")
        bar.setWidth(2)
        bar.draw(win)

    input("press <Enter> to quit")
    win.close()

main()