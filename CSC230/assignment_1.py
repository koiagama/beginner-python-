#CSC230 - 21
#Assignment 1
# September 25, 2025

import math

def main():
    # explaining what the program does
    print("This program approximates the value of pi")
    print("by summing a fixed number of terms in a series.")

    # user input
    num = int(input("How many terms should I use?: "))

    # start with 0 as the sum
    approx_pi = 0

    # math portion! the loop part
    for i in range(num):
        term = 4 * ((-1) ** i) / (2 * i + 1)  # alternating series
        approx_pi = approx_pi + term  # instead of +=

    # output results
    print("Approximation to pi is:", approx_pi)
    print("Difference from math.pi is:", math.pi - approx_pi)

main()
