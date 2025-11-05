'''

Name= Yash Goyal
Date=4/10/25
Title=Analyzing and Reporting Students Grades

'''

#  Task 1
print("-"*50)

print("        Welcome to the Gradebook Analyzer     ")            #a welcome message along with function menu

print("-"*50)

print("Select an option to continue.....")

print("1.) Enter Student Grades Manually")

print("2.) Exit")

# Task 2
choice=int(input(" Enter a choice from (1,2): "))

marks_dict={}     #empty dictionay
if (choice==1):
    print("You Have selected to enter grade manually.") 

    def work():          #manually enter student details like name, marks
        Student_Name=input(" Enter student name: ")
        Student_Marks=float(input(" Enter student marks: "))

        print(Student_Name,Student_Marks)
        marks_dict[Student_Name]= Student_Marks
    
    def store():              #applying loop to enter mutliple data of student
        num=int(input("Enter how many student data you want to enter: "))

        for i in range(1,num+1):
            work()
        

    store()
    student_data=marks_dict
    
    print(student_data)
    
    print(" Student data saved succesfully....")

# task 3
    def calculate_average(marks_dict):
        total = sum(marks_dict.values())               # To find the average 
        count=  len(marks_dict)
        average = total/count 

        return average
    
    def calculate_median(marks_dict):
        marks= sorted(marks_dict.values())
        n = len(marks)

        if n%2 == 1:                 #if the sorted value is not an even number 
            return marks[n//2]
        else:
            return (marks[n//2 - 1] + marks[n//2])/2
    
    def find_max_score(marks_dict):       # to find the max value from the dictionary 
        if not marks_dict:
            return None, None
        max_name = max(marks_dict,key=marks_dict.get)
        return max_name,marks_dict[max_name]
    
    def find_min_score(marks_dict):
        if not marks_dict:            #to find the min value from the dictionary
            return None, None
        min_name=min(marks_dict,key=marks_dict.get)
        return min_name, marks_dict[min_name]
    
    # Result Display
    def show_statistics(marks_dict):
       print("\n----- Grade Statistics -----")
       print(f"Average Marks: {calculate_average(marks_dict):.2f}")
       print(f"Median Marks: {calculate_median(marks_dict):.2f}")
    
       max_name, max_score = find_max_score(marks_dict)
       min_name, min_score = find_min_score(marks_dict)

       print(f"Highest Score: {max_name} with {max_score}")
       print(f"Lowest Score: {min_name} with {min_score}")
    print("----------------------------\n")

   # --- Task 4: Grade Assignment and Distribution ---

    def assign_grades(marks_dict):              #using function to assign grade system so that it is easy to call it
      grades = {}
      for name, marks in marks_dict.items():
        if marks >= 90:
           grades[name] = "A"
        elif marks >= 80:
           grades[name] = "B"
        elif marks >= 70:
           grades[name] = "C"
        elif marks >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
      return grades


    def grade_distribution(grades):           #grade distribution among student
        distribution = {}
        for grade in grades.values():
            distribution[grade] = distribution.get(grade, 0) + 1

        print("\n------ Grade Distribution ------")
        for grade, count in distribution.items():
            print(f"Grade {grade}: {count} student(s)")
        print("--------------------------------\n")

    # --- Task 5: Pass/Fail Filter ---

    def pass_fail_filter(marks_dict):
        passed_students = [name for name, m in marks_dict.items() if m >= 40]
        failed_students = [name for name, m in marks_dict.items() if m < 40]

        print("\n------ Pass/Fail Summary ------")
        print(f"Passed Students ({len(passed_students)}): {passed_students}")
        print(f"Failed Students ({len(failed_students)}): {failed_students}")
        print("--------------------------------\n")


    # --- Task 6: Results Table and Menu Loop ---

    def display_results(marks_dict, grades):
        print("\n------ Final Results ------")
        print(f"{'Name':<12}{'Marks':<10}{'Grade'}")
        print("-" * 30)
        for name, marks in marks_dict.items():
            print(f"{name:<12}{marks:<10}{grades[name]}")
        print("-" * 30)


    def main_menu():
        while True:
            print("\n========== Gradebook Analyzer ==========")
            print("1. Enter Student Data and Analyze")
            print("2. Exit")
            choice = input("Enter your choice (1/2): ")

            if choice == "1":
                marks_dict = {}
                n = int(input("Enter how many students: "))
                for i in range(n):
                    name = input("Enter student name: ")
                    marks = int(input("Enter student marks: "))
                    marks_dict[name] = marks

            # --- Call All Functions ---
    show_statistics(marks_dict)

    grades = assign_grades(marks_dict)
    grade_distribution(grades)
    pass_fail_filter(marks_dict)
    display_results(marks_dict, grades)

            
elif (choice==2):
    print("Exiting from the programming")
else:
    print("Enter a valid input from the choice")