import apiClient from "./apiClient";

// Get all courses
export const getAllCourses = () => {
  return apiClient.get("/courses");
};

// Get course by ID
export const getCourseById = (id) => {
  return apiClient.get(`/courses/${id}`);
};

// Enroll student
export const enrollStudent = (studentId, courseId) => {
  return apiClient.post("/enroll", {
    studentId,
    courseId,
  });
};