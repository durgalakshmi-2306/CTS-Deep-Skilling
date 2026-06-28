import mysql.connector
import time

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="durga",   # Replace with your password
    database="college_db"
)

cur = con.cursor()

# Step 58: Start timer
start = time.time()

cur.execute("""
SELECT e.enrollment_id,
       s.first_name,
       s.last_name
FROM enrollments e
JOIN students s
ON e.student_id = s.student_id
""")

rows = cur.fetchall()

# Step 58: Stop timer
end = time.time()

print("1 query executed")
print("Time:", end - start)

for row in rows:
    print(row)

con.close()

# Comparison of database round-trips:
# N+1 Version:
# 15 queries executed
# Time: More round-trips because one query is executed per enrollment.

# JOIN Version:
# 1 query executed
# Time: 0.0007512569427490234 seconds

# Real-world scenario:
# If there are 10,000 enrollments,
# N+1 version -> 10,001 queries
# JOIN version -> 1 query

# Conclusion:
# The JOIN approach is much faster and avoids the N+1 problem.