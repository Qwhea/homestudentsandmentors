from itertools import count


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self._finished_courses = []
        self._courses_in_progress = []
        self.grades = {}

    @property
    def courses(self):
       return self._courses_in_progress

    def add_courses(self, course_name):
        if course_name not in self._courses_in_progress:
            self._courses_in_progress.append(course_name)
        else:
            print("Такой курс уже есть")

    @property
    def finished_courses(self):
        return self._finished_courses

    def finish_course(self, course_name):
        if course_name in self._courses_in_progress:
            self._courses_in_progress.remove(course_name)
            self._finished_courses.append(course_name)
        else:
            print("Такого курса нет")

    def __str__(self):
        return f'''
Студент
Имя: {self.name}
Фамилия: {self.surname}
Средняя оценка за домашние задания: {self.average()}
Курсы в процессе изучения: {self._courses_in_progress}
Завершенные курсы: {self.finished_courses}
'''

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.average() > other.average()
        else:
            print("Можно сравнивать только студентов")

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.average() >= other.average()
        else:
            print("Можно сравнивать только студентов")

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.average() == other.average()
        else:
            print("Можно сравнивать только студентов")



    def average(self):
        total = 0
        count = 0
        for grade in self.grades.values():
            total += sum(grade)
            count += len(grade)
        return total / count if count > 0 else f'Оценок нет'

    def rate_lecturer(self, mentor, course, grade):
        if course in self.courses:
            mentor.receive_rate(course, grade)
        else:
            print(f'У студента {self.name} {self.surname} нет курса {course}')


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self._courses_attached = []

    @property
    def courses_attached(self):
        return self._courses_attached

    def add_course(self, course_name):
        if course_name not in self._courses_attached:
            self._courses_attached.append(course_name)
        else:
            print("Такой курс уже есть")

class Reviewer(Mentor):

    def __str__(self):
        return f'''
Эксперт
Имя: {self.name}
Фамилия: {self.surname}'''

    def receive_rate(self,course, grade):
        print(f'Проверяющий не получает оценки')

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
            print(f'Оценка {grade} поставлена студенту {student.name} по курсу {course}')
            return True
        else:
            print(f'У студента {student.name} {student.surname} нет курса {course}')
            return False

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        return f'''
Лектор
Имя: {self.name}
Фамилия: {self.surname}
Средняя оценка за лекции: {self.average()}'''

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.average() > other.average()
        else:
            print("Можно сравнивать только лекторов")

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.average() >= other.average()
        else:
            print("Можно сравнивать только лекторов")

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.average() == other.average()
        else:
            print("Можно сравнивать только лекторов")

    def average(self):
        total = 0
        count = 0

        for grade in self.grades.values():
            total += sum(grade)
            count += len(grade)

        return total / count if count > 0 else f'Оценок нет'


    def rate_hw(self, student, course, grade):
        print("Лектор не ставит оценки")

    def receive_rate(self,course, grade):
        if course in self.courses_attached:
            if course in self.grades:
                self.grades[course] += [grade]
            else:
                self.grades[course] = [grade]
                print(f'Оценка {grade} поставлена')
        else:
            print(f'Такого курса у лектора нет!')


def average_grade(students, course):
    total = 0
    count = 0
    for student in students:
        if isinstance(student, Student) and course in student.grades:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    if count > 0:
        print(f'Средняя оценка учеников по курсу {course}: {total / count:.1f}')
    else:
        print(f'Нет оценок по курсу {course}')

def average_lecturer_grade(lecturers, course):
    total = 0
    count = 0
    for lecturer in lecturers:
        if isinstance(lecturer, Lecturer) and course in lecturer.grades:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    if count > 0:
        print(f'Средняя оценка лекторов за лекции по курсу {course}: {total / count:.1f}')
    else:
        print(f'Нет оценок за лекции по курсу {course}')

lecturer = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Михаил', 'Михайлов')

reviewer = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Сидор', 'Сидоров')

student = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Иванов', 'Иван', 'М')

student.add_courses('Python')
student.add_courses('C++')

student2.add_courses('Python')
student2.add_courses('Java')

lecturer.add_course('Python')
lecturer.add_course('C++')

lecturer2.add_course('Python')
lecturer2.add_course('PHP')

reviewer.add_course('Python')
reviewer.add_course('PHP')
reviewer.add_course('C++')
reviewer2.add_course('PHP')

student.rate_lecturer(lecturer, 'C++', 10)
student.rate_lecturer(lecturer2, 'PHP', 9)

student2.rate_lecturer(lecturer, 'Python', 8)
student2.rate_lecturer(lecturer2, 'Python', 7)

lecturer.rate_hw(student, 'Python', 10)

reviewer.rate_hw(student, 'Python', 10)
reviewer.rate_hw(student2, 'Python', 9)
reviewer2.rate_hw(student, 'PHP', 8)

student.finish_course('Python')


print(student)
print(student2)
print(lecturer)
print(lecturer2)
print(reviewer)
print(reviewer2)

if student > student2:
    print(f'Студент {student.name} {student.surname} по средней оценке лучше чем {student2.name} {student2.surname}')
else:
    print(f'Студент {student2.name} {student2.surname} по средней оценке лучше чем {student.name} {student.surname}')

if lecturer > lecturer2:
    print(f'Лектор {lecturer.name} {lecturer.surname} по средней оценке лучше чем {lecturer2.name} {lecturer2.surname}')
else:
    print(f'Лектор {lecturer2.name} {lecturer2.surname} по средней оценке лучше чем {lecturer.name} {lecturer.surname}')

average_grade([student, student2], 'Python')
average_lecturer_grade([lecturer, lecturer2],  'Python')

print(isinstance(lecturer, Lecturer))