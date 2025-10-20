def intro():
    print("This program will calculate the amount of cash and change you have!")

def main():
    intro()

    # cash
    Twenty = int(input("How many twenty dollar bills do you have?: "))
    Ten = int(input("How many ten dollar bills do you have?: "))
    Five = int(input("How many five dollar bills do you have?: "))
    One = int(input("How many one dollar bills do you have?: "))
    cash_total = Twenty*20 + Ten*10 + Five*5 + One*1
    print("Your total in cash is", cash_total)

    # change
    Q = int(input("How many quarters?: "))
    D = int(input("How many dimes?: "))
    N = int(input("How many nickels?: "))
    P = int(input("How many pennies?: "))
    change_total = Q*0.25 + D*0.10 + N*0.05 + P*0.01
    print("Your total in coins is", change_total)

    # grand total
    total = cash_total + change_total
    print("Your total money is", total)

main()
