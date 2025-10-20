#exam 1 - csc 230

from graphics import*
def main():
  print("chaos program!")
  n = int(input("what is your number?: "))

  for i in range(10):
    n = 3.9 * n * (1 - n)
    print(n)
main()