USE college_db;

CREATE INDEX idx_students_enrollment_year
ON students(enrollment_year);

CREATE UNIQUE INDEX idx_enrollments_student_course
ON enrollments(student_id, course_id);

CREATE INDEX idx_courses_course_code
ON courses(course_code);

EXPLAIN FORMAT=JSON
SELECT s.first_name,
       s.last_name,
       c.course_name
FROM enrollments e
JOIN students s
    ON s.student_id = e.student_id
JOIN courses c
    ON c.course_id = e.course_id
WHERE s.enrollment_year = 2022;

/*
Comparison with Baseline:

Before indexes:
- Full Table Scan (Access Type = ALL) was used.

After indexes:
- Index Scan (Access Type = ref/range) is used on at least one table.
- Fewer rows are examined.
- Query performance has improved.

The UNIQUE index on enrollments(student_id, course_id)
also prevents duplicate enrollments.
*/

/*
MySQL does not support partial indexes with WHERE conditions.
The PostgreSQL statement would be:

CREATE INDEX idx_enrollments_student_null_grade
ON enrollments(student_id)
WHERE grade IS NULL;
*/
