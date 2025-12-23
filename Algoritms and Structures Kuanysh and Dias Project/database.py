class StudentDatabase:
    def __init__(self):
        self.students = {}  # Hash Table/Dictionary
        self.students_list = []  # Array/List
        self.majors = set()  # Set для уникальных специальностей

    def add_student(self, student):
        """Добавление студента"""
        if student.student_id in self.students:
            print(f"Студент с ID {student.student_id} уже существует")
            return False

        self.students[student.student_id] = student
        self.students_list.append(student)
        self.majors.add(student.major)
        return True

    def remove_student(self, student_id):
        """Удаление студента"""
        if student_id in self.students:
            student = self.students[student_id]
            del self.students[student_id]
            self.students_list = [s for s in self.students_list if s.student_id != student_id]
            return student
        return None

    def get_student(self, student_id):
        """Получение студента по ID"""
        return self.students.get(student_id)

    def get_all_students(self):
        """Получение всех студентов"""
        return self.students_list.copy()

    def get_students_by_major(self, major):
        """Получение студентов по специальности"""
        return [s for s in self.students_list if s.major == major]

    def count_students(self):
        """Количество студентов"""
        return len(self.students_list)