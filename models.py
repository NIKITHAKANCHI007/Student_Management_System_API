
from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base


# Department Table
class Department(Base):
    __tablename__ = "Department"

    department_id = Column(Integer, primary_key=True, index=True)
    department_name = Column(String(100), nullable=False)
    hod_name = Column(String(100), nullable=True)


# Student Table
class Student(Base):
    __tablename__ = "Student"

    student_id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=True)
    age = Column(Integer, nullable=True)
    department_id = Column(
        Integer,
        ForeignKey("Department.department_id"),
        nullable=True
    )


