def Substraction(A,B):
    sub = A-B
    return sub

def Multiplication(A,B):
    return A*B

def Divide(A,B):
    return A/B

def Addition(A,B):
    return A+B



def main():
    A = int(input("Enter the First No"))
    B = int(input("Enter the Second No"))

    Result = Substraction(A, B)
    print("Substraction is :",Result)

    Result = Addition(A, B)
    print("Addition is :",Result)

    Result = Multiplication(A, B)
    print("Multiplication is :",Result)

    Result = Divide(A, B)
    print("Division is",Result)

if __name__=="__main__":
    main()
    