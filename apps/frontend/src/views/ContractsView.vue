<template>
  <div class="contracts">
    <h1>Contracts</h1>
    <p class="subtitle">Manage your legal contracts</p>
    
    <div class="actions">
      <button class="btn btn-primary">Upload Contract</button>
    </div>

    <div class="contracts-list">
      <p class="placeholder">No contracts yet. Upload your first contract to get started.</p>
    </div>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.contracts {
  padding: 2rem 0;
}

h1 {
  color: #2c3e50;
  margin-bottom: 0.5rem;
}

.subtitle {
  color: #666;
  margin-bottom: 2rem;
}

.actions {
  margin-bottom: 2rem;
}

.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-primary {
  background: #667eea;
  color: white;
}

.btn-primary:hover {
  background: #5568d3;
}

.contracts-list {
  background: white;
  border-radius: 8px;
  padding: 3rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.placeholder {
  text-align: center;
  color: #999;
}
</style>

