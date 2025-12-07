student,names,score ={},[],{}
subjects = ['Maths','Physics','Chemistry','Hindi','English']
while True:
    name = input("Please enter Your name or enter 'Done' for completed.").strip().title()
    if name == 'Done':
        break
    if not name:
        print('Your name can not be empty, Please enter your name.')
        continue
    elif name in names:
        print(f'The name {name} already exists in the system, Please enter a new name.')
        continue
    else:
        names.append(name)
        marks = {}
        for subject in subjects:
            while True:
                try:
                    mark = int(input(f'Please enter your {subject} marks:'))
                    if 0 <= mark <= 100:
                        marks[subject] = mark
                        break
                    else:
                        print('Invalid marks, Please enter a valid marks between 0 to 100.')
                except ValueError:
                    print('Invalid input, Please enter a valid integer between 0 and 100.')
        student[name] = marks
        average = sum(marks.values()) / len(marks)
        print(f'Hello {name}, Your average score is {average:.2f}')
for student, marks in student.items():
    total_marks = 0
    total_subjects = len(marks)
    for subject, mark in marks.items():
        total_marks += mark
    average_score = total_marks / total_subjects
    print(f'Hello {student}, Your average score is {average_score:.2f}')
    if 90 < average_score <= 100:
        print(f"Hello {student}, Your grade is 'A'and You are doing Excellent.")
    elif 80 < average_score <= 90:
        print(f"Hello {student}, Your grade is 'B' and You are doing Great.")
    elif 70 < average_score <= 80:
        print(f"Hello {student}, Your grade is 'C' and You are doing Good.")
    elif 60 < average_score <= 70:
        print(f"Hello {student}, Your grade is 'D' and You need to improve.")
    else:
        print(f"Hello {student}, Your grade is 'F' and You have Failed the Exam.")