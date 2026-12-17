<template>
  <div class="toast-host" aria-live="polite" aria-atomic="true">
    <TransitionGroup name="toast">
      <div
        v-for="toast in ui.toasts"
        :key="toast.id"
        class="toast"
        :class="`toast-${toast.type}`"
        role="status"
      >
        <span class="dot" aria-hidden="true"></span>
        <p>{{ toast.message }}</p>
        <button type="button" aria-label="Dismiss notification" @click="ui.dismiss(toast.id)">
          ×
        </button>
      </div>
    </TransitionGroup>
  </div>
</template>

<script setup>
import useUiStore from '@/stores/ui'

const ui = useUiStore()
</script>

<style scoped>
.toast-host {
  position: fixed;
  top: 18px;
  right: 18px;
  z-index: 3000;
  display: flex;
  flex-direction: column;
  gap: 10px;
  width: min(360px, calc(100vw - 32px));
  pointer-events: none;
}

.toast {
  pointer-events: auto;
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 13px 14px;
  border-radius: 14px;
  background: #fff;
  border: 1px solid var(--slate-200);
  box-shadow: var(--shadow-md);
}

.toast p {
  flex: 1;
  font-size: 0.86rem;
  line-height: 1.45;
  color: var(--slate-700);
  font-weight: 500;
}

.toast button {
  border: none;
  background: transparent;
  color: var(--slate-400);
  font-size: 1.1rem;
  line-height: 1;
  cursor: pointer;
  padding: 0;
}

.toast button:hover {
  color: var(--slate-700);
}

.dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  margin-top: 5px;
  flex-shrink: 0;
  background: var(--brand-600);
}

.toast-success .dot {
  background: var(--green-600);
}

.toast-error .dot {
  background: var(--red-600);
}

.toast-info .dot {
  background: var(--brand-600);
}

.toast-enter-active,
.toast-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateX(16px);
}
</style>
