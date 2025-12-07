names,score = [],{}
def take_input():
    while True:
        name = input('Please enter your name.').title().strip()
        if name == 'Done':
            break
        else:
            marks = list(map(int,input('Please enter your marks.').split()))
            names.append(name)
            score[name] = marks
def avg(marks_list):
    average_marks = sum(marks_list) / len(marks_list)
    return average_marks
def find_grade(average_marks):
    if 90 <= average_marks <= 100:
        grade = 'A'
    elif 80 <= average_marks < 90:
        grade = 'B'
    elif 70 <= average_marks < 80:
        grade = 'C'
    elif 60 <= average_marks < 70:
        grade = 'D'
    else:
        grade = 'fail'
    return grade
def main():
    take_input()
    for name,marks in score.items():
        avg_marks = avg(marks)
        grade = find_grade(avg_marks)
        print(f'{name}: Average marks - {avg_marks}, Grade - {grade}')
main()