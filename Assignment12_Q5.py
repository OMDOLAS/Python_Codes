def rev(a):

    for i in range(a,0,-1):
        print(i, end =" ")
    
def main():
    a = int(input("Enter the no"))

    result = rev(a)

if __name__=="__main__":
    main()
