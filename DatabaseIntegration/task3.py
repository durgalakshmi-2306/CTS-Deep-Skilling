import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="durga",  # Replace with your MySQL password
    database="college_db"
)

cur = con.cursor()

# Query 1
cur.execute("SELECT * FROM enrollments")
enrollments = cur.fetchall()

count = 1

# N additional queries
for e in enrollments:
    student_id = e[1]   # student_id column
    cur.execute(
        "SELECT first_name, last_name FROM students WHERE student_id = %s",
        (student_id,)
    )
    cur.fetchone()
    count += 1

print(count, "queries executed")

con.close()