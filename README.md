# Student Management System

## 1. Project Overview

The **Student Management System** is a desktop-based application developed using Python, PyQt5, and Microsoft SQL Server. The system is designed to simplify and improve the management of student information by providing a graphical user interface for recording, storing, retrieving, updating, and deleting student records.

The application uses a SQL Server database to maintain student information, making student record management more organized, efficient, and reliable.

The project also includes a standalone Windows executable generated using PyInstaller, allowing the application to be launched without manually running the Python source code.

## 2. Project Objectives

The main objectives of this project are:

- To develop a user-friendly application for managing student records.
- To simplify the process of registering new students.
- To provide efficient retrieval and searching of student information.
- To allow modification and deletion of existing student records.
- To store student information in a SQL Server database.
- To reduce manual record-keeping and improve data organization.
- To package the application into a standalone Windows executable.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.9 | Main programming language |
| PyQt5 | Graphical User Interface (GUI) |
| Qt Designer | Designing the application interface |
| Microsoft SQL Server | Database management |
| SQL Server Management Studio (SSMS) | Database administration |
| PyODBC | Connecting Python to SQL Server |
| PyInstaller | Creating the standalone Windows executable |
| GitHub | Source-code hosting and version control |

## 4. System Features

### 4.1 Add New Student
Allows users to register new students by entering their personal and academic information.

### 4.2 Save Student Records
Stores student information in the SQL Server database.

### 4.3 Update Student Information
Allows users to modify previously stored student records.

### 4.4 Delete Student Records
Enables users to remove student records from the database.

### 4.5 Search Student
Allows users to search for specific student records.

### 4.6 Navigate Student Records
Provides Previous and Next navigation buttons for browsing through student records.

### 4.7 Reset Form
Clears the input fields to allow new information to be entered.

### 4.8 Database Connectivity
Connects the desktop application to Microsoft SQL Server using PyODBC.

## 5. Student Information Managed

The system manages the following student details:

- Student ID
- University
- School
- County
- First Name
- Second Name
- Surname
- Gender
- Course
- Registration Number
- Year of Study

## 6. Application Screenshots

The following screenshots demonstrate the graphical interface and database structure of the Student Management System.

### 6.1 Student Management System User Interface

This screenshot shows the desktop application interface developed using PyQt5, where users can enter, manage, search, and navigate student records.

![Student Management System User Interface](images/database_design.png)

### 6.2 SQL Server Database Design

This screenshot demonstrates the database created using Microsoft SQL Server. It shows the `StudentDB` database and its `StudentDetails` table used to store student information.

![Student Management System Database](images/student_interface.png)

## 7. Complete Project Structure

The project is organized into source-code files, interface files, database connection files, screenshot resources, and standalone application build folders.

```text
StudentManagementSystem/
│
├── main.py
│
├── database.py
│
├── student_details.py
│
├── student_details.ui
│
├── test_connection.py
│
├── requirements.txt
│
├── README.md
│
├── StudentManagementSystem.spec
│
├── images/
│   ├── student_interface.png
│   └── database_design.png
│
├── build/
│   └── StudentManagementSystem/
│       ├── Analysis-00.toc
│       ├── EXE-00.toc
│       ├── PKG-00.toc
│       ├── PYZ-00.pyz
│       └── Other PyInstaller build files
│
└── dist/
    └── StudentManagementSystem.exe
```

### Description of Project Files and Directories

| File/Folder | Description |
|---|---|
| `main.py` | Contains the main application logic and functionality. |
| `database.py` | Handles the connection between Python and SQL Server. |
| `student_details.py` | Contains the generated PyQt5 interface code. |
| `student_details.ui` | Contains the graphical interface designed using Qt Designer. |
| `test_connection.py` | Used to test the database connection. |
| `requirements.txt` | Lists the Python dependencies. |
| `README.md` | Contains project documentation. |
| `StudentManagementSystem.spec` | PyInstaller configuration file generated during packaging. |
| `images/` | Contains screenshots of the application interface and database design. |
| `student_interface.png` | Screenshot of the Student Management System GUI. |
| `database_design.png` | Screenshot of the SQL Server database and student table. |
| `build/` | Contains temporary files generated during the executable build process. |
| `dist/` | Contains the generated standalone application. |
| `StudentManagementSystem.exe` | The standalone Windows executable of the Student Management System. |

## 8. Installation and Setup

### 8.1 Prerequisites

To run the application from source code, ensure that the following are installed:

1. Python 3.9 or a compatible version.
2. PyQt5.
3. Microsoft SQL Server.
4. SQL Server Management Studio (SSMS).
5. Microsoft ODBC Driver for SQL Server.
6. PyODBC.

### 8.2 Clone the Repository

Open Command Prompt and execute:

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

Navigate into the project directory:

```bash
cd StudentManagementSystem
```

### 8.3 Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

### 8.4 Configure the Database

Open SQL Server Management Studio and create a database named:

```sql
CREATE DATABASE StudentDB;
```

Create the student details table:

```sql
USE StudentDB;

CREATE TABLE StudentDetails (
    student_id INT IDENTITY(1,1) PRIMARY KEY,
    university VARCHAR(150),
    school VARCHAR(150),
    county VARCHAR(50),
    first_name VARCHAR(50),
    second_name VARCHAR(50),
    surname VARCHAR(50),
    gender VARCHAR(20),
    course VARCHAR(100),
    regno VARCHAR(50) UNIQUE,
    year_of_study VARCHAR(20)
);
```

### 8.5 Configure Database Connection

Open `database.py` and ensure that the SQL Server connection settings match the installed SQL Server instance.

The application uses Windows Authentication through PyODBC.

### 8.6 Run the Application from Source Code

Execute:

```bash
python main.py
```

The Student Management System graphical interface should open.

## 9. Standalone Windows Application

The project has been packaged into a standalone Windows executable using PyInstaller.

### 9.1 Building the Executable

PyInstaller was used to package the application using the following command:

```bash
python -m PyInstaller --onefile --console --clean --noconfirm --name StudentManagementSystem --hidden-import=pyodbc main.py
```

### 9.2 Generated Executable

After successful packaging, PyInstaller generated the executable in the `dist` directory.

**Executable name:** `StudentManagementSystem.exe`

**Executable location:**

```text
dist/StudentManagementSystem.exe
```

**Executable size:** Approximately 68 MB.

### 9.3 Running the Standalone Application

Navigate to the `dist` folder and double-click:

`StudentManagementSystem.exe`

The application can also be launched through Command Prompt:

```cmd
cd dist
StudentManagementSystem.exe
```

### 9.4 Standalone Application Requirements

Although the application is packaged into an executable, the target computer must still have:

- Windows operating system.
- A compatible Microsoft ODBC Driver for SQL Server.
- Access to a configured SQL Server instance.
- The required database and student table.

The executable packages the Python application and its collected dependencies, but does not include the SQL Server installation or database records.

## 10. Database Design

The system uses a relational database structure with `StudentDetails` as its main student information table.

- `student_id` is the primary key and is automatically generated.
- `regno` is unique for every student.
- Other fields store personal and academic information.

## 11. Future Improvements

Possible future enhancements include:

- User authentication and access control.
- Student profile photographs.
- Report generation and printing.
- Exporting student records to Excel and PDF.
- Improved search and filtering capabilities.
- Database backup and restoration.
- Improved interface design.

## 12. Conclusion

The Student Management System demonstrates the application of Python programming, graphical user interface development, and relational database management in solving practical student record-management challenges.

By integrating PyQt5 with Microsoft SQL Server, the project provides a structured desktop solution for managing student information through an accessible graphical interface.

The use of PyInstaller further demonstrates how a Python desktop application can be packaged into a standalone Windows executable for easier distribution and execution.

## 13. Project Information

**Project Name:** Student Management System

**Programming Language:** Python 3.9

**GUI Framework:** PyQt5

**Database:** Microsoft SQL Server

**Database Connectivity:** PyODBC

**Executable Packaging:** PyInstaller

**Standalone Application:** StudentManagementSystem.exe

---

*Developed as an academic software development project.*
