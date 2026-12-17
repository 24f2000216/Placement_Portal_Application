<template>
  <RouterView v-slot="{ Component }">
    <Transition name="page" mode="out-in">
      <component :is="Component" />
    </Transition>
  </RouterView>
  <ToastHost />
</template>

<script setup>
import { RouterView } from 'vue-router'
import ToastHost from '@/components/ToastHost.vue'
</script>
