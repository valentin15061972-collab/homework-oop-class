class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        grades_list = []
        for course in self.grades:
            grades_list.extend(self.grades[course])
        average_grade = sum(grades_list) / len(grades_list) if grades_list else 0
        courses_in_progress_string = ', '.join(self.courses_in_progress)
        finished_courses_string = ', '.join(self.finished_courses)
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {average_grade:.1f}\nКурсы в процессе изучения: {courses_in_progress_string}\nЗавершенные курсы: {finished_courses_string}"

    def __lt__(self, other):
        if not isinstance(other, Student):
            return "Not a Student!"
        grades_list_self = []
        for course in self.grades:
            grades_list_self.extend(self.grades[course])
        average_grade_self = sum(grades_list_self) / len(grades_list_self) if grades_list_self else 0
        grades_list_other = []
        for course in other.grades:
            grades_list_other.extend(other.grades[course])
        average_grade_other = sum(grades_list_other) / len(grades_list_other) if grades_list_other else 0
        return average_grade_self < average_grade_other


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        grades_list = []
        for course in self.grades:
            grades_list.extend(self.grades[course])
        average_grade = sum(grades_list) / len(grades_list) if grades_list else 0
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {average_grade:.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return "Not a Lecturer!"
        grades_list_self = []
        for course in self.grades:
            grades_list_self.extend(self.grades[course])
        average_grade_self = sum(grades_list_self) / len(grades_list_self) if grades_list_self else 0
        grades_list_other = []
        for course in other.grades:
            grades_list_other.extend(other.grades[course])
        average_grade_other = sum(grades_list_other) / len(grades_list_other) if grades_list_other else 0
        return average_grade_self < average_grade_other



class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

def average_student_grade(students, course):
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
            average_grade = sum(total_grades) / len(total_grades) if total_grades else 0
            return average_grade

def average_lecturer_grade(lecturers, course):
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
            average_grade = sum(total_grades) / len(total_grades) if total_grades else 0
            return average_grade


student1 = Student('Ruoy', 'Eman', 'your_gender')
student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']
student2 = Student('John', 'Doe', 'your_gender')
student2.courses_in_progress += ['Python', 'Git']
student2.finished_courses += ['Введение в программирование']

lecturer1 = Lecturer('Sun', 'Badly')
lecturer1.courses_attached += ['Python']
lecturer2 = Lecturer('Jane', 'Smith')
lecturer2.courses_attached += ['Python']

reviewer1 = Reviewer('Dan', 'Budson')
reviewer1.courses_attached += ['Python']
reviewer2 = Reviewer('Jack', 'Black')
reviewer2.courses_attached += ['Python']

reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student1, 'Python', 10)
reviewer2.rate_hw(student2, 'Python', 9)

student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Python', 9)
student2.rate_lecture(lecturer2, 'Python', 10)
student2.rate_lecture(lecturer2, 'Python', 8)

print(reviewer1)
print(reviewer2)
print()
print(lecturer1)
print(lecturer2)
print()
print(student1)
print(student2)
print()
print(student1 > student2)
print(lecturer1 > lecturer2)
print(student1 < student2)
print(lecturer1 < lecturer2)
print(student1 == student2)
print(lecturer1 == lecturer2)

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print()
print(f"Средняя оценка за домашние задания по Python: {average_student_grade(students, 'Python'):.1f}")
print(f"Средняя оценка за лекции по Python: {average_lecturer_grade(lecturers, 'Python'):.1f}")


