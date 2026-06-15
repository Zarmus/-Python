class Student :
    def __init__(self, name, age, faculty = None):
        self.name = name
        self.age = age
        self.faculty = faculty
        self.course = []
    def say(self):
        print(f"Студент: {self.name}, Возраст: {self.age}")
        if self.faculty:
            print(f"Факультет: {self.faculty.name}")
    def enroll_course(self, course): #Запись студента на курс
        self.course.append(course)
        course.add_student(self)
    def show_courses(self):
        print(f"Кусры студента {self.name}:")
        for course in self.course:
            print(f"  - {course.name}")

class Professor:
    def __init__(self, name, age, subject):
        self.name = name
        self.age = age
        self.subject = subject
        self.course = []
    def say(self):
        print(f"Преподаватель: {self.name}, Возраст: {self.age}, Предмет, который преподает: {self.subject}")
    def set_course(self,course):
        self.course.append(course) #добавление преподователя на курс
        course.professor = self # указываем, что курс введет этот профессор

class Course:
    def __init__(self, name, learning_time, language):
        self.name = name
        self.learning_time = learning_time
        self.language = language
        self.professor = None
        self.students = []
        self.faculties = []
    def say(self):
        print(f"Название курса: {self.name}, Время обучения: {self.learning_time}, На каком языке обучают: {self.language}")
    def add_student(self, student):
        if student not in self.students: #проверка студента, есть ли он в списках
            self.students.append(student)
    def bind_faculty(self, faculty): #прикрепить курс к какому-то факультету
        self.faculties.append(faculty)
        faculty.courses.append(self)
    def show_students(self):
        print(f"Студенты курса: {self.name}")
        for student in self.students:
            print(f"  - {student.name}")

class Faculty:
    def __init__(self, name, degree_levels, total_students):
        self.name = name
        self.degree_levels = degree_levels
        self.total_students = total_students
        self.courses = []
        self.students = []
        self.professors = []
    def say(self):
        print(f"Название факультета: {self.name}, Ученая степень: {self.degree_levels}, Количество студентов: {self.total_students}")
    def add_student(self, student):
        self.students.append(student)
        student.faculty = self
    def add_proffessor(self, professor):
        self.proffesors.append(professor)
    def show_course(self):
        print(f"Курсы факультета '{self.name}':")
        for courses in self.courses:
            print(f" - {courses.name}")
    def show_student(self):
        print(f"Студенты обучающиеся на этом курсе '{self.name}':")
        for student in self.students:
            print(f" - {student.name}")


faculty1 = Faculty('Фундаментальная математика', 'Специалитет', 250)
faculty2 = Faculty('Химия, физика и механика материалов', 'Бакалавр', 327)
faculty3 = Faculty('Факультет единоборств', 'Бакалавриат', 190)

course1 = Course('Математика', 36, 'Русский')
course2 = Course('Химия', 45, 'Английский')
course3 = Course('Физкультура', 30, 'Немецкий' )

professor1 = Professor('Kick Buttowsky', 52, 'Математика')
professor2 = Professor("Walter White", 63, 'Химия')
professor3 = Professor('Michael Ermantraut', 69, 'Физкультура')

student1 = Student("Fedor Kembrich", 22)
student2 = Student("Nelle Willes", 19)
student3 = Student("Dillan Douy", 21)

#Установка связей между факультетами, курсами , студентами и проффесорами
faculty1.add_student(professor1)
faculty2.add_student(professor2)
faculty3.add_student(professor3)

professor1.set_course(course1)
professor2.set_course(course2)
professor3.set_course(course3)

course1.bind_faculty(faculty1)
course2.bind_faculty(faculty2)
course3.bind_faculty(faculty3)

student1.enroll_course(course1)
student2.enroll_course(course2)
student3.enroll_course(course3)

#Информация о факультетах
faculty1.say()
faculty1.show_course()
faculty1.show_student()
print()

#Информация о студентах
student1.say()
student1.show_courses()
print()

#Информация о курсах
course1.say()
course1.show_students()
print()

#Информация о преподователей
professor1.say()
