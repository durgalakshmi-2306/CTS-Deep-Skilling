<template>
  <div>
    <h2>Course Details</h2>

    <div v-if="course">
      <h3>{{ course.name }}</h3>
      <p><strong>Description:</strong> {{ course.description }}</p>
      <p><strong>Duration:</strong> {{ course.duration }}</p>
    </div>

    <div v-else>
      Loading course...
    </div>
  </div>
</template>

<script>
import { getCourseById } from "@/api/courseApi";

export default {
  data() {
    return {
      course: null,
    };
  },

  async mounted() {
    const id = this.$route.params.id;

    try {
      this.course = await getCourseById(id);
    } catch (err) {
      console.log(err.message);
    }
  },
};
</script>