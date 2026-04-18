try :
    a = int(input("Enter the First number : "))
    b = int(input("Enter the second Number : "))

    print("what kind of operation do you want to perform. Press + for addition \n Press - for subtraction \n Press / for division \n Press * for multiplication")

    o = input("Enter Operation : ")
    match o:
        case "+":
            print(f"The result is: {a+b}")
        case "-":
            print(f"The result is: {a-b}")
        case "*":
            print(f"The result is: {a*b}")
        case "/":
            print(f"The result is: {a/b}")
        
except Exception as e:
    print("Enter a valid value of a and b")        