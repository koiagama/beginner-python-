#lab6_2
#csc230

def main():
    print("This program will calculate odd numbers and the sum of their cubes!")
    n = int(input("Please enter a value for N: "))

    sumOddN = 0
    sumOddNCubes = 0

    print("The first", n, "odd natural numbers are:")

    for i in range(1, 2 * n, 2):
        print(i)
        sumOddN = sumOddN + i
        sumOddNCubes = sumOddNCubes + i ** 3

    print("The sum of the first", n, "odd natural numbers is", sumOddN)
    print("The sum of the cubes of those numbers is", sumOddNCubes)

main()
