
from pydantic import BaseModel


# Department Schema
class DepartmentCreate(BaseModel):
    department_name: str
    hod_name: str | None = None


class DepartmentResponse(BaseModel):
    department_id: int
    department_name: str
    hod_name: str | None = None


# Student Schema
class StudentCreate(BaseModel):
    student_name: str
    email: str | None = None
    age: int | None = None
    department_id: int | None = None


class StudentResponse(BaseModel):
    student_id: int
    student_name: str
    email: str | None = None
    age: int | None = None
    department_id: int | None = None
