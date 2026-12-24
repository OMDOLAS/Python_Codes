def chkgreater(No1,No2):
    
    if (No1> No2):
        return True
    else:
        return False

def main():

    result = None
    print("Please Enter the two No: ")

    No1= int(input("Enter the first No: "))
    No2= int(input("Enter the Second No: "))

    result = chkgreater(No1, No2)

    if (result== True):
        print("First No is greater than second No")
    else:
        print("Second No is greater than First No")

if __name__ == "__main__":
    main()