class Student:
    def __init__(self, id, name, age, major):
        self.id = id
        self.name = name
        self.major = major
        self.age = age
        self.grades = [] # this list is empty right now , we gonna fiil it by grade by the function add_grades !!
                         # grades is an attribute but we did nit put it in def __init__ ... because we need it as an empty list in the first
                         # so we called this attribute one of the parametrs of the class !!
    def add_grades(self):
        grade = input("Enter the grade , write 'end' for stop :") # end is a condition to help us to exite from the loop while after selecting our grades
        while True:
            if grade == "end":
                print("Done")
                break
            else:
                grade = float(grade) # do not forget float to convert grades into real numbers.... 
                self.grades.append(grade)
                grade = input("Enter the grade , write 'end' for stop :") 
    def calculate_avgearge_student_score(self):
        grade_sum = 0
        for g in self.grades:
            grade_sum += g
        return grade_sum / len(self.grades)
    def student_pass_or_fail(self, avg_grades):
        if avg_grades > 10:
            return "Pass"
        else:
            return "Fail"
    def students_report(self):
        print(f"Id : {self.id}")
        print(f"Full name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Mjor : {self.major}")
        print(f"Average score : {Student.calculate_avgearge_student_score(self)}")  # you notice 'Student' before the function calculate_avgearge_student_score ..
                                                                                    # it is the name of the class ...
                                                                                    # i put it because there is no an object of Student YET !!
                                                                                    # So this is an exeption for the function calculate_avgearge_student_score just in when we want to 
                                                                                    # call it inside the class and before creating a class !!




class ClassA:
    def __init__(self, class_name):
        self.class_name = class_name
        self.students = [] ## AAA .. we want in this new class to organize students (the previous class ) into a new class we Called it class_A
                            ## so we create the attribute class_name : the name of the spesilization for Exp : 1st preparatory class
                            # and the atribute (self.students) is an empty list we want to append into it some Students : (SOME OBJECTS WICH BELONG TO Student class)
        
        ## NOW THE MOTHODS !!
    def creat_and_add_sudent(self): ## we create the sudents object and append it in self.students.. ##


        s = Student(input("Enter the students's id :"), input("Enter the students's name :"), input("Enter the students's age :"), input("Enter the students's major :"))
        # we craete it ,, now we want to append it
        self.students.append(s)  # s represents the all of the objects we just craeted
        print("Done !!")
    def show_sudent_report(self):
        # but want an information from student , for example we use the name 
        n = input("Enter the student's name :") 
        for i in self.students: #we want to search about this students fisrt
            if i.name == n: ## here we find the stdent ...... ATTENTTION : i HERE REPRESENTS THE FUUL OBJECT SO WE CAN USE i.name !!
                i.students_report() ## the report function in student class !... it is usefull now
                break # break to exit from the loop
        else:
            print(f"No student with the name : {n} in the  management system") ## the algorithm did not find the student with the necesser name !!

                 # do nor forget f string
    
    def show_students_who_passed(self):
        for i in self.students:
            # first we need the average score of each single student
            avg_score = i.calculate_avgearge_student_score()
            pass_or_fail = i.student_pass_or_fail(avg_score) ## avg_scre is a varible in student_pass_or_fail .. see in the functions structure
            if pass_or_fail == "Pass":
                i.students_report()
                print("-------------------------------------")
            else:
                pass # we wont any thing in else so we put the python key : pass


    #we repeat add grade fuction , we use the previous to organize the new students grades 
    def add_grade_for_a_student(self):
        s_name = input("Enter the student name :") 
        for i in self.students:
            if i.name == s_name:
                i.add_grades() ## that is the previous function !!
                break
        else:
            print(f"No student with the name : {s_name} in the  management system")


            ## ------------------------------- The First Chalenge -------------------------------



    def remove_student(self):
        name = input("Enter the student's name you want to remove :") ## enter the name of a student alredy created in self.students
        for student in self.students: ## searching for a student
            if student.name == name:   ## we find the student 
                self.students.remove(student)   ## this for removing the student ... notice that we removed the whole object from self.students !!!
                print("Done")
                break  ## stop the loop because we find our target 
        else:
            print(f"No student with name : {name}")  # if the loop did not stop .. so after the loop 'for' exited the list : self.students
                                                      # with no removing the object .. so there is no student with the name ...  that's it 



class_a = ClassA("Programming") ## the class_A object , we want just one , and many for class of Student

# the choices :
print("1.creat_and_add_sudent")
print("2.add_grade_for_a_student")
print("3.remove_student_from_the_class")
print("4.show_students_who_passed")
print("5.remove_a_student_by_name")

while True:
    c = int(input("Enter your choice for the above choices, enter just number to make it easy :"))
    if c == 1:
        class_a.creat_and_add_sudent()
    elif c == 2:
        class_a.add_grade_for_a_student()     ## YOU SHOULD ADD GRADES FOR ALL OBJECTS OF STUDENTS BEFOR APPLYING THE FUNCTION show_students_who_passed !!
    elif c == 3:
        class_a.show_sudent_report()
    elif c == 4:
        class_a.show_students_who_passed()
    elif c == 5:
        class_a.remove_student()


# that's it !! 
        




