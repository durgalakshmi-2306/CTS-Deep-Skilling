from sqlalchemy import (
    create_engine, Column, Integer, String, Date,
    ForeignKey, DECIMAL, Boolean, Time
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


# -------------------------
# Department Table
# -------------------------
class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True, autoincrement=True)
    dept_name = Column(String(100), nullable=False)
    hod_name = Column(String(100))
    budget = Column(DECIMAL(12, 2))

    students = relationship("Student", back_populates="department")
    courses = relationship("Course", back_populates="department")


# -------------------------
# Student Table
# -------------------------
class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, autoincrement=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    date_of_birth = Column(Date)
    department_id = Column(
        Integer,
        ForeignKey("departments.department_id")
    )

    # New Column
    is_active = Column(Boolean, default=True, nullable=False)

    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student")


# -------------------------
# Course Table
# -------------------------
class Course(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True, autoincrement=True)
    course_name = Column(String(100), nullable=False)
    course_code = Column(String(50), unique=True)
    credits = Column(Integer)
    department_id = Column(
        Integer,
        ForeignKey("departments.department_id")
    )

    department = relationship("Department", back_populates="courses")
    enrollments = relationship("Enrollment", back_populates="course")
    schedules = relationship(
        "CourseSchedule",
        back_populates="course"
    )


# -------------------------
# Enrollment Table
# -------------------------
class Enrollment(Base):
    __tablename__ = "enrollments"

    enrollment_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    student_id = Column(
        Integer,
        ForeignKey("students.student_id")
    )
    course_id = Column(
        Integer,
        ForeignKey("courses.course_id")
    )
    semester = Column(String(20))
    grade = Column(String(10))

    student = relationship(
        "Student",
        back_populates="enrollments"
    )
    course = relationship(
        "Course",
        back_populates="enrollments"
    )


# -------------------------
# Course Schedule Table
# -------------------------
class CourseSchedule(Base):
    __tablename__ = "course_schedules"

    schedule_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    course_id = Column(
        Integer,
        ForeignKey("courses.course_id"),
        nullable=False
    )
    day_of_week = Column(String(20), nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)

    course = relationship(
        "Course",
        back_populates="schedules"
    )


# Database Connection
engine = create_engine(
    "mysql+mysqlconnector://root:durga@localhost/college_db",
    echo=True
)

# Base.metadata.create_all(engine)