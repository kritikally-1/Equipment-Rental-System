<script setup>
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

onMounted(() => {

    console.log(route.params.id)

})
</script>

<template>
  <div class="container">
    <h1 class="text-center mt-5">Edit Equipment</h1>
    <p class="text-center mt-3">This is the Edit Equipment page.</p>
  </div>
</template>