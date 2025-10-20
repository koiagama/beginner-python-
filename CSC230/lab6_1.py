#lab6_1
#csc230 - 21
#singing a nursery ryhme

# cow part
def moo ():
    print("old MacDonald had a farm, Ee-igh, Ee-igh, oh!")
    print("and on that farm he had a cow")
    print("with a moo moo here and a moo moo there")
    print("here a moo moo there a moo moo")
# pig part
def oink ():
    print("old MacDonald had a farm, Ee-igh, Ee-igh, oh!")
    print("and on that farm he had a pig")
    print("with a oink oink here and a oink oink there")
    print("here a oink oink there a oink oink")
# hedgehog part
def dinsdale ():
    print("old MacDonald had a farm, Ee-igh, Ee-igh, oh!")
    print("and on that farm he had a hedgehog")
    print("with a dinsdale  here and a dinsdale there")
    print("here a dinsdale  there a dinsdale")
#function created to not lose track of functions + 
#easier to seperate the functions
def last():
    print("Old MacDonald had a farm, Ee-igh, Ee-igh, oh!")

def main():
    moo()
    last()
    print()
    oink()
    last()
    print()
    dinsdale()
    last()
    print()
main()