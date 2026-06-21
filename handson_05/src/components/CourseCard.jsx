function CourseCard({
  name,
  code,
  credits,
  grade,
  onEnroll
}) {
  return (
    <div className="course-card">
      <h2>{name}</h2>

      <p>Code: {code}</p>
      <p>Credits: {credits}</p>
      <p>Grade: {grade}</p>

      <button onClick={onEnroll}>
        Enroll
      </button>
    </div>
  );
}

export default CourseCard;