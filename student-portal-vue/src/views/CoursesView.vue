<template>
  <div>
    <h2>All Courses</h2>

    <div v-if="courses.length">
      <ul>
        <li v-for="course in courses" :key="course.id">
          <router-link :to="'/courses/' + course.id">
            {{ course.name }}
          </router-link>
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