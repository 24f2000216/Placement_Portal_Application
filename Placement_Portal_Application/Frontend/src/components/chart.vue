<template>
  <div class="viz-dashboard">
    <div class="viz-row featured">
      <div class="viz-card">
        <div class="card-header">
          <div class="title-group">
            <h3>Placement Performance Trend</h3>
            <p>Monthly tracking of successful offers vs. applications</p>
          </div>
          <div class="card-actions">
            <button class="icon-btn">⇪ Export</button>
          </div>
        </div>
        
        <div class="chart-wrapper">
          <canvas id="placementTrendChart"></canvas>
        </div>
      </div>
    </div>

    <div class="viz-row multi-grid">
      <div class="viz-card">
        <div class="card-header">
          <h3>Hiring by Department</h3>
        </div>
        <div class="chart-wrapper small">
          <canvas id="deptDistChart"></canvas>
        </div>
      </div>

      <div class="viz-card">
        <div class="card-header">
          <h3>CTC Distribution (LPA)</h3>
        </div>
        <div class="chart-wrapper small">
          <canvas id="salaryDistChart"></canvas>
        </div>
      </div>
    </div>
  </div>
</template>
<style scoped>
/* Main Grid Layout */
.viz-dashboard {
  display: flex;
  flex-direction: column;
  gap: 24px;
  width: 100%;
}

.viz-row.multi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 24px;
}

/* Analysis Card Styling */
.viz-card {
  background: #ffffff;
  border-radius: 20px;
  border: 1px solid #eef2f6;
  padding: 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.03);
  display: flex;
  flex-direction: column;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
}

.card-header h3 {
  font-size: 1.1rem;
  font-weight: 700;
  color: #1e293b;
  margin: 0;
}

.card-header p {
  font-size: 0.85rem;
  color: #64748b;
  margin-top: 4px;
}

/* CHART.JS WRAPPER: Essential for responsiveness */
.chart-wrapper {
  position: relative; /* Chart.js needs this */
  width: 100%;
  height: 350px; /* High-level overview height */
  margin-top: auto;
}

.chart-wrapper.small {
  height: 280px; /* Height for smaller, side-by-side charts */
}

/* Customizing the Icon Button */
.icon-btn {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  padding: 6px 12px;
  border-radius: 8px;
  font-size: 0.8rem;
  font-weight: 600;
  color: #4f46e5;
  cursor: pointer;
  transition: all 0.2s ease;
}

.icon-btn:hover {
  background: #eef2ff;
  border-color: #c7d2fe;
}

/* Responsive Overrides */
@media (max-width: 768px) {
  .viz-row.multi-grid {
    grid-template-columns: 1fr;
  }
  
  .chart-wrapper {
    height: 250px;
  }
}
</style>