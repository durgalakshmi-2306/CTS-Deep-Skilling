from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, joinedload

from models import Department, Student, Course, Enrollment

# Enable SQL logging (IMPORTANT for Task 3)
engine = create_engine("mysql+mysqlconnector://root:durga@localhost/college_db", echo=True)

Session = sessionmaker(bind=engine)
session = Session()


# -----------------------------
# READ: Computer Science Students
# -----------------------------
print("Computer Science Students:")

students = (
    session.query(Student)
    .join(Department)
    .filter(Department.dept_name == "Computer Science")
    .all()
)

for s in students:
    print(s.student_id, s.first_name, s.last_name)


# -----------------------------
# READ: Enrollments (N+1 FIX using joinedload)
# -----------------------------
print("\nEnrollments (Optimized with joinedload):")

enrollments = (
    session.query(Enrollment)
    .options(
        joinedload(Enrollment.student),
        joinedload(Enrollment.course)
    )
    .all()
)

for e in enrollments:
    print(e.student.first_name, "-", e.course.course_name)


# -----------------------------
# INSERT: Add one new student (duplicate-safe)
# -----------------------------
existing = session.query(Student).filter_by(
    email="durga.l@college.edu"
).first()

if not existing:
    new_student = Student(
        first_name="Durga",
        last_name="L",
        email="durga.l@college.edu",
        department_id=1,
        enrollment_year=2023
    )

    session.add(new_student)
    session.commit()
    print("\nNew student inserted.")
else:
    print("\nStudent already exists, skipping insert.")


# -----------------------------
# UPDATE: Student enrollment year
# -----------------------------
student = (
    session.query(Student)
    .filter(Student.email == "durga.l@college.edu")
    .first()
)

if student:
    student.enrollment_year = 2025
    session.commit()
    print("Enrollment year updated.")


# -----------------------------
# DELETE: First enrollment
# -----------------------------
enrollment = session.query(Enrollment).first()

if enrollment:
    session.delete(enrollment)
    session.commit()
    print("One enrollment deleted.")


# Close session
session.close()