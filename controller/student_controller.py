
from model.student import Student
from model.student_dao import StudentDAO


class StudentController:

    def __init__(self):
        self.dao = StudentDAO()

    def add_student(self, name, age, course, email, phone):

        student = Student(
            None, name, age, course, email, phone
        )

        return self.dao.insert_student(student)

    def display_students(self):
        return self.dao.get_all_students()

    def search_student(self, id):
        return self.dao.search_student(id)

    def update_student(self, id, name, age, course, email, phone):

        student = Student(
            id, name, age, course, email, phone
        )

        return self.dao.update_student(student)

    def delete_student(self, id):
        return self.dao.delete_student(id)