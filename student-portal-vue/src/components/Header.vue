<template>
  <header>
    <h1>Student Portal</h1>

    <p>
      Enrolled Courses:
      {{ store.enrolledCourses.length }}
    </p>
  </header>
</template>

<script setup>
import { useEnrollmentStore } from '../stores/enrollment'

const store = useEnrollmentStore()
</script>

<style scoped>
header {
  background-color: #42b983;
  color: white;
  padding: 20px;
  text-align: center;
}
</style>