def Factor(no):
    for i in range(1,no+1):
        if no %i==0:
            print(i, end =" ")
def main():
    result = int(input("Enter the No :"))
    Factor(no=result)

if __name__=="__main__":
    main()
