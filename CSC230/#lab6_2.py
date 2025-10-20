#lab6_2
#csc230 - 21
#october 9th, 2025

# calculate the first four odd numbers of user input
def sumOddN(n):
    for i in range(0, n+4, 2):
        sumOddN = i 
# calcuate the cubic value the sumOddN i
    for i in range(0, n+4, 2):
        sumOddNCubes = i**3

def main():
    print("This program will calculate odd and cubes of the following numbers!")
    n = int(input("please enter a value for N: "))

    sumOddN()

    print("the sum of the first four odd natural numbers is", sumOddN)
    print("the sum of the cubes of those numbers is", sumOddNCubes)

main()