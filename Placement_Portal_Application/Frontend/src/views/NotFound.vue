<template>
  <div class="notfound">
    <div class="panel">
      <span class="eyebrow">404</span>
      <h1>This page does not exist</h1>
      <p>The link may be broken, or the page may have moved.</p>
      <div class="actions">
        <RouterLink to="/" class="btn-primary">Back to home</RouterLink>
        <RouterLink to="/login" class="btn-secondary">Sign in</RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { RouterLink } from 'vue-router'
</script>

<style scoped>
.notfound {
  min-height: 100vh;
  display: grid;
  place-items: center;
  padding: 24px;
  background: radial-gradient(circle at top, #eef2ff, transparent 55%),
    var(--slate-50);
}

.panel {
  max-width: 460px;
  text-align: center;
  background: #fff;
  border: 1px solid var(--slate-200);
  border-radius: var(--radius-xl);
  padding: 48px 36px;
  box-shadow: var(--shadow-md);
}

.eyebrow {
  display: inline-block;
  font-weight: 800;
  letter-spacing: 0.2em;
  color: var(--brand-600);
  background: var(--brand-50);
  padding: 6px 14px;
  border-radius: 999px;
  margin-bottom: 18px;
}

h1 {
  font-size: 1.7rem;
  margin-bottom: 10px;
}

p {
  color: var(--slate-500);
  margin-bottom: 26px;
}

.actions {
  display: flex;
  gap: 12px;
  justify-content: center;
  flex-wrap: wrap;
}
</style>
