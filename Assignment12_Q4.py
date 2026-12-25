def rev(a):

    for i in range(1,a+1,1):
        print(i, end =" ")
    
def main():
    a = int(input("Enter the no"))

    result = rev(a)

if __name__=="__main__":
    main()
