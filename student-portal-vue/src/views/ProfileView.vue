<template>
  <div>
    <h2>Profile</h2>

    <div v-if="profile">
      <p>Name: {{ profile.name }}</p>
      <p>Email: {{ profile.email }}</p>
      <p>Role: {{ profile.role }}</p>
    </div>

    <div v-else>
      Loading...
    </div>
  </div>
</template>

<script>
import apiClient from "@/api/apiClient";

export default {
  data() {
    return {
      profile: null,
    };
  },

  async mounted() {
    try {
      this.profile = await apiClient.get("/profile");
      console.log(this.profile); // check in console
    } catch (err) {
      console.log(err.message);
    }
  },
};
</script>