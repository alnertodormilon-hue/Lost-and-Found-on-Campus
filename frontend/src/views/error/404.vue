<template>
  <div class="error-page">
    <div class="error-content">
      <div class="error-icon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <circle cx="12" cy="12" r="10"/>
          <path d="M16 16s-1.5-2-4-2-4 2-4 2M9 10h.01M15 10h.01"/>
        </svg>
      </div>
      <h1>404</h1>
      <p>页面不存在</p>
      <div class="error-actions">
        <el-button type="primary" size="large" @click="$router.push('/home')">
          返回首页
        </el-button>
        <el-button size="large" @click="$router.back()">
          返回上一页
        </el-button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.error-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #F8FAFC;
}

.error-content {
  text-align: center;
  padding: 40px;
}

.error-icon {
  width: 100px;
  height: 100px;
  margin: 0 auto 24px;
  background: linear-gradient(135deg, #FEE2E2 0%, #FECACA 100%);
  border-radius: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.error-icon svg {
  width: 48px;
  height: 48px;
  color: #DC2626;
}

.error-content h1 {
  font-size: 72px;
  font-weight: 800;
  color: #1E293B;
  margin-bottom: 8px;
  line-height: 1;
}

.error-content p {
  font-size: 18px;
  color: #64748B;
  margin-bottom: 32px;
}

.error-actions {
  display: flex;
  gap: 16px;
  justify-content: center;
}
</style>
