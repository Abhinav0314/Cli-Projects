from datetime import datetime
students = {}
def get_student_name():
    while True:
        try:
            student_name = input('Enter the student name: ').strip().title()
            if student_name:
                return student_name
            else:
                print('Invalid input. Please enter a non-empty name.')
        except Exception:
            print('Invalid input. Please enter a valid name.')
def get_valid_date():
    while True:
        try:
            date = input('Enter the date (DD/MM/YYYY).').strip()
            datetime.strptime(date, '%d/%m/%Y').date()
            return date
        except ValueError:
            print('Invalid input. Please enter a valid date (DD/MM/YYYY).')
def get_valid_attendance():
    while True:
        try:
            attendance = input(f'Is the student present? (yes/no).').strip().lower()
            if attendance == 'yes':
                return True
            elif attendance == 'no':
                return False
            else:
                raise ValueError
        except ValueError:
            print('Invalid input. Please enter yes or no.')
            return None
def add_student():
    student_name = get_student_name()
    if student_name not in students:
        students[student_name] = []
        print(f'The student {student_name} has been addeed succcessfully.')
    else:
        print(f'The student {student_name} already exists in sytem.')
def mark_attendance():
    student_name = get_student_name()
    if student_name in students:
        date = get_valid_date()
        if date:
            present = get_valid_attendance()
            if present is not None:
                students[student_name].append({'date' : date, 'present' : present})
                status = 'present' if present else 'absent'
                print(f'The attendance of {student_name} has been marked as {status} on {date} successfully. ')
            else:
                print(f'The student {student_name} do not exist in the system.')
def view_attendance():
    student_name = get_student_name()
    if student_name in students:
        if students[student_name]:
            print(f'Attendance for {student_name}:')
            for record in students[student_name]:
                status = 'Present' if record['present'] else 'Absent'
                print(f'Date: {record["date"]}, status: {status}')
        else:
            print(f'No attendance records found for {student_name}.')
    else:
        print(f'The student {student_name} do not exist in the system.')
def attendance_percentage():
    student_name = get_student_name()
    if student_name in students:
        total_days = len(students[student_name])
        present_days = sum(record['present'] for record in students[student_name])
        if total_days > 0:
            percentage = (present_days / total_days) * 100
            print(f'The Attendance percentage for {student_name}: {percentage:.2f}%')
        else:
            print(f'No attendance records found for {student_name}.')
def main_menu():
    while True:
        try:
            print('CLASS ATTENDANCE TRACKER')
            print('1. Add Student')
            print('2. Mark Attendance')
            print('3. View Attendance')
            print('4. Attendance Percentage')
            print('5. Exit')
            choice = input('Please enter your choice (1-4).').strip()
            if choice == '1':
                add_student()
            elif choice == '2':
                mark_attendance()
            elif choice == '3':
                view_attendance()
            elif choice == '4':
                attendance_percentage()
            elif choice == '5':
                print('Exiting the program')
                break
            else:
                raise ValueError
        except ValueError:
            print('Invalid choice,Please enter a valid choice.')    
main_menu()