
from fastapi import FastAPI
from sqlalchemy import text
from database import engine
from fastapi import Depends
from sqlalchemy.orm import Session
import models
import schemas
from dependencies import get_db
app = FastAPI(
    title="Student Management System",
    description="API for managing students and departments",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management System API",
        "status": "Running successfully"
    }
@app.get("/test-db")
def test_database():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DB_NAME()"))

        return {
            "message": "Database connected successfully!",
            "database": result.scalar()
        }

@app.post("/departments/")
def create_department(
    department: schemas.DepartmentCreate,
    db: Session = Depends(get_db)
):
    new_department = models.Department(
        department_name=department.department_name,
        hod_name=department.hod_name
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department

@app.get("/departments/")
def get_departments(db: Session = Depends(get_db)):

    departments = db.query(models.Department).all()

    return departments


@app.get("/departments/{department_id}")
def get_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = db.query(models.Department).filter(
        models.Department.department_id == department_id
    ).first()

    if department is None:
        return {"message": "Department not found"}

    return department

@app.put("/departments/{department_id}")
def update_department(
    department_id: int,
    department: schemas.DepartmentCreate,
    db: Session = Depends(get_db)
):
    existing_department = db.query(models.Department).filter(
        models.Department.department_id == department_id
    ).first()

    if existing_department is None:
        return {"message": "Department not found"}

    existing_department.department_name = department.department_name
    existing_department.hod_name = department.hod_name

    db.commit()
    db.refresh(existing_department)

    return existing_department



@app.delete("/departments/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = db.query(models.Department).filter(
        models.Department.department_id == department_id
    ).first()

    if department is None:
        return {"message": "Department not found"}

    students = db.query(models.Student).filter(
        models.Student.department_id == department_id
    ).first()

    if students is not None:
        return {
            "message": "Cannot delete department because students are assigned to it"
        }

    db.delete(department)
    db.commit()

    return {"message": "Department deleted successfully"}

# CREATE STUDENT
@app.post("/students/")
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):
    new_student = models.Student(
        student_name=student.student_name,
        email=student.email,
        age=student.age,
        department_id=student.department_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student created successfully",
        "student_id": new_student.student_id
    }


# GET ALL STUDENTS
@app.get("/students/")
def get_students(db: Session = Depends(get_db)):

    students = db.query(models.Student).all()

    return students

# GET STUDENT BY ID
@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()

    if student is None:
        return {"message": "Student not found"}

    return student


# UPDATE STUDENT
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: schemas.StudentCreate,
    db: Session = Depends(get_db)
):
    existing_student = db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()

    if existing_student is None:
        return {"message": "Student not found"}

    existing_student.student_name = student.student_name
    existing_student.email = student.email
    existing_student.age = student.age
    existing_student.department_id = student.department_id

    db.commit()
    db.refresh(existing_student)

    return {
        "message": "Student updated successfully"
    }

# DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()

    if student is None:
        return {"message": "Student not found"}

    db.delete(student)
    db.commit()

    return {
        "message": "Student deleted successfully"
    }