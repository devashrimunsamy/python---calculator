def calculator():
    print("\n  CALCULATOR  \n")   
    while True:
        print("Choose desired operation:")
        print("1.Addition(+)")
        print("2.Subtraction(-)")
        print("3.Multiplication(*)")
        print("4.Division(/)")
        print("5.Power(**)")
        print("6.Modulus(%)")
        print("7.Done") 
        
        choice = input("\n Enter your choice of operation(1-7): \n")
    
        if choice=="7":
            print("Calculation done.")
            break
    
        if choice not in ["1","2","3","4","5","6"]:
            print("Invalid operation choice. Try again")
            continue
    
        try:
            numOne = float(input("Enter first number:"))
            numTwo = float(input("Enter second number:"))
        
            if choice=="1":
                result=numOne+numTwo
        
            elif choice=="2":
                result=numOne-numTwo
            
            elif choice=="3":
                result=numOne*numTwo
        
            elif choice=="4":
                if numTwo!=0:
                    result=numOne/numTwo
                else:
                    print("Invalid operation. Cannot divide by 0")
                    continue
    
            elif choice=="5":
                result=numOne**numTwo
            
            elif choice=="6":
                if numTwo!=0:
                    result=numOne%numTwo 
                else:
                    print("Invalid operation. Cannot calculate modulus by 0")
                    continue
                
            print("Result: ",result)
            
        except ValueError:
            print("Invalid entry. Only numbers are allowed")
        
        
calculator()