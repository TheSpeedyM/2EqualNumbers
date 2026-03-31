def checkifsame(n1, n2):
    if ((n1 ^ n2) != 0):
        print("The Numbers are not equal")
    else:
        print("The Numbers are equal")


n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))

checkifsame(n1, n2)