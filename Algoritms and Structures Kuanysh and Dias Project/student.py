class Student:
    def __init__(self, student_id, name, grade, age, major, raw_data=None):
        self.student_id = student_id
        self.name = name
        self.grade = grade
        self.age = age
        self.major = major
        self.raw_data = raw_data  # Все данные из CSV строки

    def __str__(self):
        return f"{self.student_id}: {self.name} ({self.grade}) - {self.major}"

    def __repr__(self):
        return self.__str__()

    def to_dict(self):
        result = {
            'student_id': self.student_id,
            'name': self.name,
            'grade': self.grade,
            'age': self.age,
            'major': self.major
        }
        if self.raw_data:
            result.update(self.raw_data)
        return result