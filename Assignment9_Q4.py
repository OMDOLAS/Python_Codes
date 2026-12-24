def Cube(a):
    return a * a * a

def main():
    result = 0

    a = int(input("Enter the Number: "))

    result =Cube(a)

    print("Cube is : ", result)

if __name__ == "__main__":
    main()