<template>
  <div class="home">
    <div class="hero">
      <h1>Welcome to Contract AI</h1>
      <p>Intelligent legal contract management powered by AI</p>
      <button class="cta-button" @click="$router.push('/contracts')">
        Get Started
      </button>
    </div>

    <div class="features">
      <div class="feature-card">
        <h3>📄 Contract Analysis</h3>
        <p>Automatically analyze and extract key information from contracts</p>
      </div>
      <div class="feature-card">
        <h3>🤖 AI-Powered</h3>
        <p>Leverage AI to identify risks and opportunities in legal documents</p>
      </div>
      <div class="feature-card">
        <h3>📊 Smart Dashboard</h3>
        <p>Track and manage all your contracts in one centralized location</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
.home {
  padding: 2rem 0;
}

.hero {
  text-align: center;
  padding: 4rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 12px;
  margin-bottom: 3rem;
}

.hero h1 {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.hero p {
  font-size: 1.25rem;
  margin-bottom: 2rem;
  opacity: 0.9;
}

.cta-button {
  background: white;
  color: #667eea;
  border: none;
  padding: 1rem 2rem;
  font-size: 1.1rem;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
  transition: transform 0.2s, box-shadow 0.2s;
}

.cta-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.feature-card {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: transform 0.2s, box-shadow 0.2s;
}

.feature-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px rgba(0,0,0,0.15);
}

.feature-card h3 {
  margin-bottom: 1rem;
  color: #2c3e50;
}

.feature-card p {
  color: #666;
  line-height: 1.6;
}
</style>

