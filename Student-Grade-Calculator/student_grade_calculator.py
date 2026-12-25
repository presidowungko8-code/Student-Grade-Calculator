print("\nSTUDENT GRADE CALCULATOR")
name = input("\nEnter Name:")
math = int(input("Enter Math Score:"))
biology = int(input("Enter Biology Score:"))
chemistry = int(input("Enter Chemistry Score:"))
economics = int(input("Enter Economics Score:"))
geography = int(input("Enter Geography Score:"))
english = int(input("Enter English Score:"))
government = int(input("Enter Government Score:"))
literature = int(input("Enter Literature Score:"))
history = int(input("Enter History Score:"))
physics = int(input("Enter Physics Score:"))
composition = int(input("Enter Composition Score:"))
bible = int(input("Enter Bible Score:"))
total = math+biology+chemistry+economics+geography+english+government+literature+history+physics+composition+bible
average = total/12
print("\nStudent Performance")
print("\nName:" , name)
print("Math Score:" , math)
print("Biology Score:" , biology)
print("Chemistry Score:" , chemistry)
print("Economics Score:" , economics)
print("Geography Score:" , geography)
print("English Score:" , english)
print("Government Score:" , government)
print("Literature Score:" , literature)
print("History Score:" , history)
print("Physics Score:" , physics)
print("Composition Score:" , composition)
print("Bible score:" , bible)
print("\nTotal:", total)
print("\nAverage:", round(average,2))
if average>=95 and average<=100 :
    letter_grade = "A+"
    print("Grade: A+")
    gpa = "4.0"
    print("GPA: 4.0")
elif average>=90 and average<= 94 :
    letter_grade = "A"
    print("Grade: A")
    gpa = "4.0"
    print("GPA: 4.0")
elif average >=85 and average<=89 :
    letter_grade = "B+"
    print("Grade: B+")
    gpa = "3.5"
    print("GPA: 3.5")
elif average >=80 and average<=84 :
    letter_grade = "B"
    print("Grade: B")
    gpa = "3.0"
    print("GPA: 3.0")
elif average>=75 and average<=79 :
    letter_grade = "C+"
    print("Grade: C+")
    gpa = "2.5"
    print("GPA: 2.5")
elif average>=70 and average<=74 :
    letter_grade = "C"
    print("Grade: C")
    gpa ="2.0"
    print("GPA: 2.0")
elif average>=65 and average<=69 :
    letter_grade = "D+"
    print("Grade: D+")
    gpa = "1.5"
    print("GPA: 1.5")
elif average>=60 and average<=64 :
    letter_grade = "D"
    print("Grade: D")
    gpa = "1.0"
    print("GPA: 1.0")
else :
    letter_grade = "F"
    print("Grade: F")
    gpa = "0"
if letter_grade == "A+" or letter_grade == "A" :
    print("\nScale: Excellent")
elif letter_grade == "B+" or letter_grade == "B" :
    print("\nScale: Very Good")
elif letter_grade == "C+" or letter_grade == "C" :
    print("\nScale: Good")
else :
    print("\nScale:Needs Improvement")
print('           \n"THE RACE IS NOT TO THE SWIFT,BUT HE THAT ENDURES TO THE END"         ')