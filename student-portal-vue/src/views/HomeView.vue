<template>
  <div>
    <h2>Home</h2>

    <h3>Featured Courses</h3>

    <div v-if="courses.length">
      <ul>
        <li v-for="course in courses" :key="course.id">
          {{ course.name }}
        </li>
      </ul>
    </div>

    <div v-else>
      Loading courses...
    </div>
  </div>
</template>

<script>
import { getAllCourses } from "@/api/courseApi";

export default {
  data() {
    return {
      courses: [],
    };
  },

  async mounted() {
    try {
      this.courses = await getAllCourses();
    } catch (err) {
      console.log(err.message);
    }
  },
};
</script>