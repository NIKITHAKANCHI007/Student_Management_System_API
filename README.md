# Student Management System API

## Project Overview
The Student Management System API is a REST API developed using Python, FastAPI, SQLAlchemy, and Microsoft SQL Server.

It allows users to manage student and department records through CRUD operations (Create, Read, Update, Delete).

## Technologies Used
- Python
- FastAPI
- Microsoft SQL Server
- SQLAlchemy
- Pydantic
- PyODBC
- Uvicorn

## Project Structure

```text
student_project_api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── dependencies.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Features

### Department Management
- Create a department
- View all departments
- View a department by ID
- Update department details
- Delete a department safely

### Student Management
- Add a student
- View all students
- View a student by ID
- Update student details
- Delete a student

## Database
The project uses Microsoft SQL Server as its database.

Database name: StudentManagementSystem

Tables:
- Department
- Student

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd student_project_api
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Configure your SQL Server connection in database.py.

7. Run the application:

```bash
python -m uvicorn main:app --reload
```

## API Documentation

After starting the application, open:

http://127.0.0.1:8000/docs

Swagger UI allows users to test all API endpoints.

## Learning Outcome

Through this project, I learned how to:
- Develop REST APIs using FastAPI.
- Connect Python applications to Microsoft SQL Server.
- Use SQLAlchemy for database operations.
- Implement CRUD operations.
- Test APIs using Swagger UI.

## Author
Kanchi Nikitha