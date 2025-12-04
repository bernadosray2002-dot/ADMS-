from typing import List

from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select

from database import engine, create_db_and_tables
from models import Student, Subject, Enrollment

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# ---------- STUDENTS ----------

@app.post("/students/", response_model=Student)
def create_student(student: Student):
    with Session(engine) as session:
        session.add(student)
        session.commit()
        session.refresh(student)
        return student


@app.get("/students/", response_model=List[Student])
def read_students():
    with Session(engine) as session:
        students = session.exec(select(Student)).all()
        return students


@app.get("/students/{student_id}", response_model=Student)
def read_student(student_id: int):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        return student


@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, new_student: Student):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")

        student.first_name = new_student.first_name
        student.last_name = new_student.last_name
        student.year_level = new_student.year_level
        student.email = new_student.email

        session.add(student)
        session.commit()
        session.refresh(student)
        return student


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with Session(engine) as session:
        student = session.get(Student, student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        session.delete(student)
        session.commit()
        return {"ok": True}


# ---------- SUBJECTS ----------

@app.post("/subjects/", response_model=Subject)
def create_subject(subject: Subject):
    with Session(engine) as session:
        session.add(subject)
        session.commit()
        session.refresh(subject)
        return subject


@app.get("/subjects/", response_model=List[Subject])
def read_subjects():
    with Session(engine) as session:
        subjects = session.exec(select(Subject)).all()
        return subjects


@app.get("/subjects/{subject_id}", response_model=Subject)
def read_subject(subject_id: int):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")
        return subject


@app.put("/subjects/{subject_id}", response_model=Subject)
def update_subject(subject_id: int, new_subject: Subject):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")

        subject.code = new_subject.code
        subject.name = new_subject.name
        subject.units = new_subject.units
        subject.description = new_subject.description

        session.add(subject)
        session.commit()
        session.refresh(subject)
        return subject


@app.delete("/subjects/{subject_id}")
def delete_subject(subject_id: int):
    with Session(engine) as session:
        subject = session.get(Subject, subject_id)
        if not subject:
            raise HTTPException(status_code=404, detail="Subject not found")
        session.delete(subject)
        session.commit()
        return {"ok": True}


# ---------- ENROLLMENTS ----------

@app.post("/enrollments/", response_model=Enrollment)
def create_enrollment(enrollment: Enrollment):
    with Session(engine) as session:
        session.add(enrollment)
        session.commit()
        session.refresh(enrollment)
        return enrollment


@app.get("/enrollments/", response_model=List[Enrollment])
def read_enrollments():
    with Session(engine) as session:
        enrollments = session.exec(select(Enrollment)).all()
        return enrollments


@app.get("/enrollments/{enrollment_id}", response_model=Enrollment)
def read_enrollment(enrollment_id: int):
    with Session(engine) as session:
        enrollment = session.get(Enrollment, enrollment_id)
        if not enrollment:
            raise HTTPException(status_code=404, detail="Enrollment not found")
        return enrollment


@app.put("/enrollments/{enrollment_id}", response_model=Enrollment)
def update_enrollment(enrollment_id: int, new_enrollment: Enrollment):
    with Session(engine) as session:
        enrollment = session.get(Enrollment, enrollment_id)
        if not enrollment:
            raise HTTPException(status_code=404, detail="Enrollment not found")

        enrollment.student_name = new_enrollment.student_name
        enrollment.subject_code = new_enrollment.subject_code
        enrollment.semester = new_enrollment.semester
        enrollment.school_year = new_enrollment.school_year

        session.add(enrollment)
        session.commit()
        session.refresh(enrollment)
        return enrollment


@app.delete("/enrollments/{enrollment_id}")
def delete_enrollment(enrollment_id: int):
    with Session(engine) as session:
        enrollment = session.get(Enrollment, enrollment_id)
        if not enrollment:
            raise HTTPException(status_code=404, detail="Enrollment not found")
        session.delete(enrollment)
        session.commit()
        return {"ok": True}

@app.get("/")
def read_root():
    return {"message": "API is running!"}