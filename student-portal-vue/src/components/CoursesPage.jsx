import React, { useEffect } from "react";
import { useDispatch, useSelector } from "react-redux";
import { fetchAllCourses } from "../redux/coursesSlice";
import {
  selectCourses,
  selectCoursesLoading,
  selectCoursesError,
} from "../redux/coursesSelectors";

const CoursesPage = () => {
  const dispatch = useDispatch();

  const courses = useSelector(selectCourses);
  const loading = useSelector(selectCoursesLoading);
  const error = useSelector(selectCoursesError);

  useEffect(() => {
    dispatch(fetchAllCourses());
  }, [dispatch]);

  if (loading) return <p>Loading courses...</p>;
  if (error) return <p>Error: {error}</p>;

  return (
    <div>
      <h2>Courses</h2>

      <ul>
        {courses.map((course) => (
          <li key={course.id}>
            {course.name}
          </li>
        ))}
      </ul>
    </div>
  );
};

export default CoursesPage;