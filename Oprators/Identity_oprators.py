x = 10

if type(x) is int:
    print("10 is an integer!")

y = 25.7

if type(y) is not float:
    print("This isnt a float its probably an integer")
else:
    print("It is a float")
    
a = 10
b = -10

print("a << 1 =", a << 1)
print("a << -1 =", a >> 1)

a = -15
b = -5

print("a << 1 =", a << 1)
print("a << -1 =", a >> 1)



print("Tell me the marks of 5 of your subjects from your tests.")

subject_1 = int(input("Tell your marks for subject 1: "))
subject_2 = int(input("Tell your marks for subject 2: "))
subject_3 = int(input("Tell your marks for subject 3: "))
subject_4 = int(input("Tell your marks for subject 4: "))
subject_5 = int(input("Tell your marks for subject 5: "))

total_marks_subjects = subject_1 + subject_2 + subject_3 + subject_4 + subject_5

avarage_subject_marks = int(total_marks_subjects/5)

if avarage_subject_marks in range(50,100):
    print ("You have passed!")
elif avarage_subject_marks not in range(50,100):
    print("You have unforutatly failed...")
