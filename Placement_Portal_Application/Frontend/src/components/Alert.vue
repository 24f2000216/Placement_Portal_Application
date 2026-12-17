<template>
  <Transition name="alert">
    <div
      v-if="alert && alert.message"
      class="alert"
      :class="alert.status_code == 0 ? 'alert-success' : 'alert-error'"
      role="status"
    >
      <span class="indicator" aria-hidden="true"></span>
      <p>{{ alert.message }}</p>
      <button type="button" aria-label="Dismiss message" @click="$emit('reset')">×</button>
    </div>
  </Transition>
</template>

<script setup>
import { defineProps } from 'vue'

defineProps({
  alert: {
    type: Object,
    required: true,
  },
})
</script>

<style scoped>
.alert {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 13px 16px;
  border-radius: 14px;
  border: 1px solid var(--slate-200);
  background: #fff;
  box-shadow: var(--shadow-sm);
  margin-bottom: 18px;
}

.alert p {
  flex: 1;
  font-size: 0.86rem;
  font-weight: 500;
  line-height: 1.45;
}

.alert button {
  border: none;
  background: transparent;
  color: var(--slate-400);
  font-size: 1.15rem;
  line-height: 1;
  cursor: pointer;
  padding: 0;
}

.alert button:hover {
  color: var(--slate-700);
}

.indicator {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  margin-top: 5px;
  flex-shrink: 0;
}

.alert-success {
  background: var(--green-50);
  border-color: var(--green-100);
}

.alert-success p {
  color: var(--green-700);
}

.alert-success .indicator {
  background: var(--green-600);
}

.alert-error {
  background: var(--red-50);
  border-color: var(--red-100);
}

.alert-error p {
  color: var(--red-700);
}

.alert-error .indicator {
  background: var(--red-600);
}

.alert-enter-active,
.alert-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.alert-enter-from,
.alert-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}
</style>
