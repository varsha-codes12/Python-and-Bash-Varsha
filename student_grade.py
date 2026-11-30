students = {"Varsha" : 'A', "Ram" : 'C', "Megha" : 'B'}
while True:
    print("1.Add student")
    print("2.Update student grade")
    print("3.Display all students")
    print("4.Exit")
    print("-" * 32)
    choice = int(input("enter your choice:"))
    if choice == 1:
        print("-" * 32)
        name = input("enter name of the student: ")
        grade = input("enter grade:")
        students[name] = grade
        print("student added successfully.")
        print("-" * 32)    
    elif choice == 2:
        print("-" * 32)
        name = input("enter student name to update grade:")
        if name in students:
            new_grade = input("enter new grade:")
            students[name] = new_grade 
            print("grade updated successfully.") 
            print("-" * 32)  
        else :
            print("student not found.") 
            print("-" * 32)   
    elif choice == 3:
        print("-" * 32)
        for name, grade in students.items(): 
            print(f"{name}: {grade}")
        print("-" * 32)    
    elif choice == 4:
        print("-" * 32)
        break
    else :
        print("Invalid choice!!")

            