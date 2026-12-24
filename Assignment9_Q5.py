def divide(a):
    if (a % 3 == 0 and a % 5 == 0):
        return True
    else:
        return False

def main():
    
    result = None
    print("Enter the number to check whether it is divisble by 3 and 5:")

    a = int(input("Enter the number: "))

    result = divide(a)

    if(result == True):
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")
    
if __name__ == "__main__":
    main()