
import sys

from PyQt5 import QtWidgets
from student_details import Ui_MainWindow
from database import connect_db


class StudentApp(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.conn = connect_db()
        self.current_id = None
        self.current_regno = None

        if self.conn is None:
            QtWidgets.QMessageBox.critical(
                self,
                "Database Error",
                "Unable to connect to StudentDB."
            )

        # CONNECT BUTTONS
        self.ui.pushButton.clicked.connect(self.add_new)
        self.ui.pushButton_2.clicked.connect(self.save_student)
        self.ui.pushButton_3.clicked.connect(self.delete_student)
        self.ui.pushButton_4.clicked.connect(self.previous_student)
        self.ui.pushButton_5.clicked.connect(self.next_student)
        self.ui.pushButton_6.clicked.connect(self.search_student)
        self.ui.pushButton_7.clicked.connect(self.close)
        self.ui.pushButton_8.clicked.connect(self.reset_form)
        self.ui.pushButton_9.clicked.connect(self.update_student)

    # CHECK DATABASE CONNECTION
    def check_connection(self):

        if self.conn is None:
            QtWidgets.QMessageBox.warning(
                self,
                "Database Error",
                "Please check your SQL Server connection."
            )
            return False

        return True

    # GET GENDER
    def get_gender(self):

        if self.ui.radioButton.isChecked():
            return "Female"

        elif self.ui.radioButton_2.isChecked():
            return "Male"

        elif self.ui.radioButton_3.isChecked():
            return "Others"

        return ""

    # GET STUDENT INFORMATION
    def get_data(self):

        return (
            self.ui.lineEdit_2.text().strip(),
            self.ui.comboBox.currentText().strip(),
            self.ui.comboBox_3.currentText().strip(),
            self.ui.lineEdit_4.text().strip(),
            self.ui.lineEdit.text().strip(),
            self.ui.lineEdit_5.text().strip(),
            self.get_gender(),
            self.ui.lineEdit_6.text().strip(),
            self.ui.lineEdit_7.text().strip(),
            self.ui.comboBox_2.currentText().strip()
        )

    # VALIDATE STUDENT INFORMATION
    def validate_data(self, data):

        if not data[3]:
            QtWidgets.QMessageBox.warning(
                self, "Missing Information",
                "Please enter the student's first name."
            )
            return False

        if not data[5]:
            QtWidgets.QMessageBox.warning(
                self, "Missing Information",
                "Please enter the student's surname."
            )
            return False

        if not data[9]:
            QtWidgets.QMessageBox.warning(
                self, "Missing Information",
                "Please select the year of study."
            )
            return False

        if not data[8]:
            QtWidgets.QMessageBox.warning(
                self, "Missing Information",
                "Please enter the registration number."
            )
            return False

        return True

    # ADD NEW STUDENT
    def add_new(self):

        answer = QtWidgets.QMessageBox.question(
            self,
            "Add New Student",
            "Do you want to clear the current form "
            "and enter a new student's details?",
            QtWidgets.QMessageBox.Yes |
            QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No
        )

        if answer == QtWidgets.QMessageBox.Yes:
            self.reset_form()

    # SAVE STUDENT
    def save_student(self):

        if not self.check_connection():
            return

        data = self.get_data()

        if not self.validate_data(data):
            return

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                INSERT INTO dbo.StudentDetails (
                    university, school, county,
                    first_name, second_name, surname,
                    gender, course, regno, year_of_study
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, data)

            self.conn.commit()

            QtWidgets.QMessageBox.information(
                self,
                "Success",
                "Student details saved successfully!"
            )

            self.search_student()

        except Exception as error:
            self.conn.rollback()

            QtWidgets.QMessageBox.critical(
                self,
                "Save Error",
                str(error)
            )

    # SEARCH STUDENT USING REGISTRATION NUMBER
    def search_student(self):

        if not self.check_connection():
            return

        regno = self.ui.lineEdit_7.text().strip()

        if not regno:
            QtWidgets.QMessageBox.warning(
                self,
                "Search",
                "Enter a registration number first."
            )
            return

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                SELECT student_id, university, school, county,
                       first_name, second_name, surname,
                       gender, course, regno, year_of_study
                FROM dbo.StudentDetails
                WHERE regno = ?
            """, (regno,))

            record = cursor.fetchone()

            if record:
                self.display_student(record)

                QtWidgets.QMessageBox.information(
                    self,
                    "Search Result",
                    "Student record found."
                )

            else:
                QtWidgets.QMessageBox.information(
                    self,
                    "Search Result",
                    "No student found with that registration number."
                )

        except Exception as error:
            QtWidgets.QMessageBox.critical(
                self, "Search Error", str(error)
            )

    # DISPLAY STUDENT DETAILS
    def display_student(self, record):

        self.current_id = record[0]
        self.current_regno = record[9]

        self.ui.lineEdit_2.setText(record[1] or "")
        self.ui.comboBox.setCurrentText(record[2] or "")
        self.ui.comboBox_3.setCurrentText(record[3] or "")
        self.ui.lineEdit_4.setText(record[4] or "")
        self.ui.lineEdit.setText(record[5] or "")
        self.ui.lineEdit_5.setText(record[6] or "")

        gender = record[7]

        self.ui.radioButton.setChecked(gender == "Female")
        self.ui.radioButton_2.setChecked(gender == "Male")
        self.ui.radioButton_3.setChecked(gender == "Others")

        self.ui.lineEdit_6.setText(record[8] or "")
        self.ui.lineEdit_7.setText(record[9] or "")
        self.ui.comboBox_2.setCurrentText(record[10] or "")

    # UPDATE STUDENT
    def update_student(self):

        if not self.check_connection():
            return

        if self.current_regno is None:
            QtWidgets.QMessageBox.warning(
                self,
                "Update",
                "Search for a student before updating."
            )
            return

        data = self.get_data()

        if not self.validate_data(data):
            return

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                UPDATE dbo.StudentDetails
                SET university = ?,
                    school = ?,
                    county = ?,
                    first_name = ?,
                    second_name = ?,
                    surname = ?,
                    gender = ?,
                    course = ?,
                    regno = ?,
                    year_of_study = ?
                WHERE student_id = ?
            """, data + (self.current_id,))

            self.conn.commit()

            if cursor.rowcount > 0:
                self.current_regno = data[8]

                QtWidgets.QMessageBox.information(
                    self,
                    "Success",
                    "Student details updated successfully!"
                )

            else:
                QtWidgets.QMessageBox.warning(
                    self,
                    "Update",
                    "Student record was not found."
                )

        except Exception as error:
            self.conn.rollback()

            QtWidgets.QMessageBox.critical(
                self, "Update Error", str(error)
            )

    # DELETE STUDENT
    def delete_student(self):

        if not self.check_connection():
            return

        if self.current_id is None:
            QtWidgets.QMessageBox.warning(
                self,
                "Delete",
                "Search for a student before deleting."
            )
            return

        answer = QtWidgets.QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this student?",
            QtWidgets.QMessageBox.Yes |
            QtWidgets.QMessageBox.No
        )

        if answer == QtWidgets.QMessageBox.Yes:

            try:
                cursor = self.conn.cursor()

                cursor.execute("""
                    DELETE FROM dbo.StudentDetails
                    WHERE student_id = ?
                """, (self.current_id,))

                self.conn.commit()

                QtWidgets.QMessageBox.information(
                    self,
                    "Success",
                    "Student deleted successfully!"
                )

                self.reset_form()

            except Exception as error:
                self.conn.rollback()

                QtWidgets.QMessageBox.critical(
                    self, "Delete Error", str(error)
                )

    # RESET FORM
    def reset_form(self):

        self.ui.lineEdit_2.clear()
        self.ui.lineEdit.clear()
        self.ui.lineEdit_4.clear()
        self.ui.lineEdit_5.clear()
        self.ui.lineEdit_6.clear()
        self.ui.lineEdit_7.clear()

        # ALLOW ALL RADIO BUTTONS TO BE UNCHECKED
        radios = [
            self.ui.radioButton,
            self.ui.radioButton_2,
            self.ui.radioButton_3
        ]

        for radio in radios:
            radio.setAutoExclusive(False)
            radio.setChecked(False)
            radio.setAutoExclusive(True)

        self.ui.comboBox.setCurrentIndex(0)
        self.ui.comboBox_2.setCurrentIndex(0)
        self.ui.comboBox_3.setCurrentIndex(0)

        self.current_id = None
        self.current_regno = None

    # MOVE TO PREVIOUS STUDENT
    def previous_student(self):

        if not self.check_connection():
            return

        if self.current_id is None:
            return

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                SELECT TOP 1 student_id, university, school, county,
                       first_name, second_name, surname,
                       gender, course, regno, year_of_study
                FROM dbo.StudentDetails
                WHERE student_id < ?
                ORDER BY student_id DESC
            """, (self.current_id,))

            record = cursor.fetchone()

            if record:
                self.display_student(record)

            else:
                QtWidgets.QMessageBox.information(
                    self, "Navigation", "This is the first student."
                )

        except Exception as error:
            QtWidgets.QMessageBox.critical(
                self, "Navigation Error", str(error)
            )

    # MOVE TO NEXT STUDENT
    def next_student(self):

        if not self.check_connection():
            return

        if self.current_id is None:
            return

        try:
            cursor = self.conn.cursor()

            cursor.execute("""
                SELECT TOP 1 student_id, university, school, county,
                       first_name, second_name, surname,
                       gender, course, regno, year_of_study
                FROM dbo.StudentDetails
                WHERE student_id > ?
                ORDER BY student_id ASC
            """, (self.current_id,))

            record = cursor.fetchone()

            if record:
                self.display_student(record)

            else:
                QtWidgets.QMessageBox.information(
                    self, "Navigation", "This is the last student."
                )

        except Exception as error:
            QtWidgets.QMessageBox.critical(
                self, "Navigation Error", str(error)
            )

    # CLOSE DATABASE CONNECTION
    def closeEvent(self, event):

        if self.conn is not None:
            self.conn.close()

        event.accept()


# RUN APPLICATION
if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    window = StudentApp()
    window.show()

    sys.exit(app.exec_())
