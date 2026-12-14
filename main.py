# n=input("What is your name")
# p=int(input("What is your bid in Rupee :  "))



# b[n]=p
def fhd(bd):
    winner=""
    hb=0

    max(bd)

    for bidder in bd:
        ba=bd[bidder]
        if ba > hb:
            hb=ba
            winner=bidder


    print(f"winner is {winner} with bid amount {hb}")





b={}
cb=True
while cb:
    n = input("What is your name  \n")
    p = int(input("What is your bid in Rupee :  \n"))
    b[n] = p
    sc = input("Any other bidders type 'yes' or 'no' ? \n").lower()
    if sc == "no":
        cb=False
        fhd(b)
    elif sc == "yes":
        print("\n" * 30)











