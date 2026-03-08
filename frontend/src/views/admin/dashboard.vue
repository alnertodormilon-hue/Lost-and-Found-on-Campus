<template>
  <div class="dashboard-page">
    <!-- 统计卡片 -->
    <div class="stats-row">
      <div class="stat-card" v-for="(card, index) in statsCards" :key="index">
        <div class="stat-icon" :class="card.color">
          <el-icon>
            <component :is="card.iconComp" />
          </el-icon>
        </div>
        <div class="stat-info">
          <span class="stat-label">{{ card.label }}</span>
          <span class="stat-value">{{ card.value }}</span>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="charts-row">
      <div class="chart-card">
        <div class="chart-header">
          <h3>寻物/招领趋势</h3>
        </div>
        <div ref="trendChart" class="chart-container"></div>
      </div>

      <div class="chart-card">
        <div class="chart-header">
          <h3>物品分类占比</h3>
        </div>
        <div ref="categoryChart" class="chart-container"></div>
      </div>
    </div>

    <!-- 快捷操作 -->
    <div class="quick-actions">
      <h3>快捷管理</h3>
      <div class="actions-grid">
        <div class="action-card" @click="$router.push('/admin/items')">
          <el-icon :size="28" color="#3B82F6"><Goods /></el-icon>
          <span>物品管理</span>
        </div>
        <div class="action-card" @click="$router.push('/admin/users')">
          <el-icon :size="28" color="#8B5CF6"><User /></el-icon>
          <span>用户管理</span>
        </div>
        <div class="action-card" @click="$router.push('/admin/records')">
          <el-icon :size="28" color="#10B981"><CircleCheck /></el-icon>
          <span>找回记录</span>
        </div>
        <div class="action-card" @click="$router.push('/home')">
          <el-icon :size="28" color="#F59E0B"><HomeFilled /></el-icon>
          <span>返回前台</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted, markRaw } from 'vue'
import { Document, CircleCheck, User as UserIcon, TrendCharts, Goods, User, HomeFilled } from '@element-plus/icons-vue'
import * as echarts from 'echarts'
import { getStatistics } from '@/api/admin'

// 图表实例引用
const trendChart = ref(null)
const categoryChart = ref(null)
let trendChartInst = null
let categoryChartInst = null

// 统计卡片数据
const statsCards = reactive([
  { label: '寻物启事', value: 0, color: 'blue', iconComp: markRaw(Document) },
  { label: '招领信息', value: 0, color: 'green', iconComp: markRaw(CircleCheck) },
  { label: '已找回', value: 0, color: 'purple', iconComp: markRaw(TrendCharts) },
  { label: '注册用户', value: 0, color: 'orange', iconComp: markRaw(UserIcon) },
])

// 初始化图表
const initCharts = (categoryStats, trendStats) => {
  // 趋势图
  if (trendChart.value) {
    trendChartInst = echarts.init(trendChart.value)
    // 如果有真实趋势数据则使用，否则用默认展示
    const dates = trendStats?.map(i => i.date) || ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
    const lostData = trendStats?.map(i => i.lostCount) || [0, 0, 0, 0, 0, 0, 0]
    const foundData = trendStats?.map(i => i.foundCount) || [0, 0, 0, 0, 0, 0, 0]

    trendChartInst.setOption({
      tooltip: { trigger: 'axis' },
      legend: { data: ['寻物', '招领'], bottom: 0 },
      grid: { top: 20, right: 20, bottom: 40, left: 50 },
      xAxis: { type: 'category', data: dates, boundaryGap: false },
      yAxis: { type: 'value', minInterval: 1 },
      series: [
        {
          name: '寻物', type: 'line', smooth: true, data: lostData,
          lineStyle: { width: 2.5 },
          areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(239,68,68,0.25)' },
            { offset: 1, color: 'rgba(239,68,68,0)' },
          ])},
          itemStyle: { color: '#EF4444' },
        },
        {
          name: '招领', type: 'line', smooth: true, data: foundData,
          lineStyle: { width: 2.5 },
          areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16,185,129,0.25)' },
            { offset: 1, color: 'rgba(16,185,129,0)' },
          ])},
          itemStyle: { color: '#10B981' },
        },
      ],
    })
  }

  // 分类饼图
  if (categoryChart.value) {
    categoryChartInst = echarts.init(categoryChart.value)
    const pieData = categoryStats?.map(i => ({ name: i.category, value: i.count })) || []

    categoryChartInst.setOption({
      tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
      series: [{
        type: 'pie',
        radius: ['40%', '70%'],
        center: ['50%', '50%'],
        data: pieData,
        label: { formatter: '{b}\n{d}%', fontSize: 12 },
        itemStyle: { borderRadius: 6, borderColor: '#fff', borderWidth: 2 },
        emphasis: {
          itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0,0,0,0.15)' },
        },
      }],
      color: ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899'],
    })
  }
}

// 获取统计数据
const fetchData = async () => {
  try {
    const res = await getStatistics()
    const overview = res.overview || {}
    statsCards[0].value = overview.totalLost || 0
    statsCards[1].value = overview.totalFound || 0
    statsCards[2].value = overview.resolvedCount || 0
    statsCards[3].value = overview.userCount || 0
    initCharts(res.categoryStats, res.trend)
  } catch {
    initCharts([], [])
  }
}

// 窗口大小变化时重新调整图表
const handleResize = () => {
  trendChartInst?.resize()
  categoryChartInst?.resize()
}

onMounted(() => {
  fetchData()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  trendChartInst?.dispose()
  categoryChartInst?.dispose()
})
</script>

<style scoped>
.dashboard-page {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

/* 统计卡片 */
.stats-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 20px;
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.04);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
  background: rgba(255, 255, 255, 0.9);
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  flex-shrink: 0;
}

.stat-icon.blue { background: rgba(239, 246, 255, 0.8); color: #3B82F6; }
.stat-icon.green { background: rgba(236, 253, 245, 0.8); color: #10B981; }
.stat-icon.purple { background: rgba(245, 243, 255, 0.8); color: #8B5CF6; }
.stat-icon.orange { background: rgba(255, 247, 237, 0.8); color: #F59E0B; }

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-label {
  font-size: 13px;
  font-weight: 500;
  color: #64748B;
  margin-bottom: 4px;
}

.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #1E293B;
}

/* 图表区域 */
.charts-row {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 24px;
}

.chart-card {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 20px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.04);
  transition: all 0.3s ease;
}

.chart-card:hover {
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.chart-header h3 {
  font-size: 18px;
  font-weight: 600;
  color: #1E293B;
  margin: 0;
}

.chart-container {
  height: 280px;
}

/* 快捷操作 */
.quick-actions {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 20px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.04);
  transition: all 0.3s ease;
}

.quick-actions:hover {
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
}

.quick-actions h3 {
  font-size: 18px;
  font-weight: 600;
  color: #1E293B;
  margin: 0 0 20px;
}

.actions-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.action-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 24px;
  background: rgba(255, 255, 255, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 16px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.action-card:hover {
  background: rgba(255, 255, 255, 0.95);
  border-color: #93C5FD;
  transform: translateY(-4px);
  box-shadow: 0 10px 24px rgba(37, 99, 235, 0.1);
}

.action-card span {
  font-size: 14px;
  font-weight: 600;
  color: #475569;
}

@media (max-width: 1024px) {
  .stats-row {
    grid-template-columns: repeat(2, 1fr);
  }
  .charts-row {
    grid-template-columns: 1fr;
  }
  .actions-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>
