import { Link } from "react-router-dom";

function CoursesPage() {
  const courses = [
    { id: 1, name: "React Basics" },
    { id: 2, name: "JavaScript" },
    { id: 3, name: "HTML & CSS" }
  ];

  return (
    <div>
      <h2>Courses</h2>

      {courses.map((course) => (
        <div key={course.id}>
          <Link to={`/courses/${course.id}`}>
            {course.name}
          </Link>
        </div>
      ))}
    </div>
  );
}

export default CoursesPage;