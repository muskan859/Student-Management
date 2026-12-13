
import mysql.connector


class StudentDAO:

    def connect(self):
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="muskan",
            database="student_db"
        )
        return con

    # Insert Student

    def insert_student(self, student):

        con = self.connect()
        cursor = con.cursor()

        query = """
        INSERT INTO students
        (name, age, course, email, phone)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            student.get_name(),
            student.get_age(),
            student.get_course(),
            student.get_email(),
            student.get_phone()
        )

        cursor.execute(query, values)
        con.commit()

        cursor.close()
        con.close()

        return True

    # Display All Students

    def get_all_students(self):

        con = self.connect()
        cursor = con.cursor()

        query = "SELECT * FROM students"

        cursor.execute(query)

        records = cursor.fetchall()

        cursor.close()
        con.close()

        return records

    # Search Student

    def search_student(self, id):

        con = self.connect()
        cursor = con.cursor()

        query = "SELECT * FROM students WHERE id=%s"

        cursor.execute(query, (id,))

        record = cursor.fetchone()

        cursor.close()
        con.close()

        return record

    # Update Student

    def update_student(self, student):

        con = self.connect()
        cursor = con.cursor()

        query = """
        UPDATE students
        SET name=%s, age=%s, course=%s,
            email=%s, phone=%s
        WHERE id=%s
        """

        values = (
            student.get_name(),
            student.get_age(),
            student.get_course(),
            student.get_email(),
            student.get_phone(),
            student.get_id()
        )

        cursor.execute(query, values)
        con.commit()

        updated = cursor.rowcount

        cursor.close()
        con.close()

        return updated > 0

    # Delete Student

    def delete_student(self, id):

        con = self.connect()
        cursor = con.cursor()

        query = "DELETE FROM students WHERE id=%s"

        cursor.execute(query, (id,))
        con.commit()

        deleted = cursor.rowcount

        cursor.close()
        con.close()

        return deleted > 0