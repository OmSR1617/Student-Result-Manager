student = {}

while True:
    print("-----STUDENT RESULT MANAGER-----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Mark: "))
        student[name] = marks
        print(f"{name} Added Successfully")
        
    elif choice == "2":
        if not student:
            print("No Student Found!")
        else:
            for name,marks in student.items():
                print(name, ":", marks)
                
    elif choice == "3":
        name = input("Enter Student Name: ")
        
        if name in student:
            marks = student[name]
            
            if marks >= 40:
                print("You Passed!")
            else:
                print("Sorry, you failed!")
                
        else:
            print("Student Not Found")
            
    elif choice == "4":
        print("Exiting.....")
        break
    
    else:
        print("Please Enter Valid Input")