<template>
  <div class="auth-page">
    <!-- 全屏背景 -->
    <div class="bg-layer">
      <div class="bg-gradient"></div>
      <div class="bg-pattern"></div>
      <!-- 浮动装饰元素 -->
      <div class="floating-shapes">
        <div class="shape shape-1"></div>
        <div class="shape shape-2"></div>
        <div class="shape shape-3"></div>
        <div class="shape shape-4"></div>
        <div class="shape shape-5"></div>
        <div class="shape shape-6"></div>
      </div>
    </div>

    <!-- 品牌信息区域（放大丰富版） -->
    <div class="brand-area">
      <div class="brand-icon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"/>
        </svg>
      </div>
      <h1 class="brand-title">校园失物招领</h1>
      <p class="brand-slogan">让失物找到回家的路</p>
      <p class="brand-desc">基于智能匹配算法，连接校园中每一件遗失物品与它的主人。<br/>发布信息、搜索匹配、即时通知，高效找回您的物品。</p>

      <!-- 数据统计 -->
      <div class="stats-row">
        <div class="stat-item">
          <span class="stat-num">1000+</span>
          <span class="stat-label">累计发布</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat-item">
          <span class="stat-num">85%</span>
          <span class="stat-label">找回率</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat-item">
          <span class="stat-num">5000+</span>
          <span class="stat-label">注册用户</span>
        </div>
      </div>

      <!-- 特性标签 -->
      <div class="features">
        <div class="feature-item">
          <div class="feature-dot">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="10"/>
              <path d="M12 6v6l4 2"/>
            </svg>
          </div>
          <div class="feature-text">
            <span class="feature-name">极速匹配</span>
            <span class="feature-sub">智能算法秒级推送</span>
          </div>
        </div>
        <div class="feature-item">
          <div class="feature-dot">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
            </svg>
          </div>
          <div class="feature-text">
            <span class="feature-name">安全可靠</span>
            <span class="feature-sub">实名认证信息保护</span>
          </div>
        </div>
        <div class="feature-item">
          <div class="feature-dot">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/>
              <circle cx="9" cy="7" r="4"/>
              <path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>
            </svg>
          </div>
          <div class="feature-text">
            <span class="feature-name">社区互助</span>
            <span class="feature-sub">校园师生共建共享</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 居中浮动的登录卡片（横向紧凑布局） -->
    <div class="card-wrapper">
      <div class="form-card">
        <div class="form-header">
          <h2>{{ isLogin ? '欢迎回来' : '创建账号' }}</h2>
          <p>{{ isLogin ? '登录以继续访问系统' : '注册成为社区一员' }}</p>
        </div>

        <el-form
          ref="formRef"
          :model="form"
          :rules="rules"
          class="auth-form"
          @keyup.enter="handleSubmit"
        >
          <!-- 昵称（仅注册显示） -->
          <el-form-item v-if="!isLogin" prop="nickname">
            <div class="input-wrapper">
              <label>昵称</label>
              <el-input
                v-model="form.nickname"
                placeholder="请输入昵称"
                size="large"
                :prefix-icon="User"
              />
            </div>
          </el-form-item>

          <el-form-item prop="username">
            <div class="input-wrapper">
              <label>用户名/学号</label>
              <el-input
                v-model="form.username"
                placeholder="请输入用户名"
                size="large"
                :prefix-icon="User"
              />
            </div>
          </el-form-item>

          <el-form-item prop="password">
            <div class="input-wrapper">
              <label>密码</label>
              <el-input
                v-model="form.password"
                type="password"
                placeholder="请输入密码"
                size="large"
                show-password
                :prefix-icon="Lock"
              />
            </div>
          </el-form-item>

          <el-form-item v-if="!isLogin" prop="confirmPassword">
            <div class="input-wrapper">
              <label>确认密码</label>
              <el-input
                v-model="form.confirmPassword"
                type="password"
                placeholder="请再次输入密码"
                size="large"
                show-password
                :prefix-icon="Lock"
              />
            </div>
          </el-form-item>

          <!-- 登录身份选择（横跨两列） -->
          <el-form-item prop="role" v-if="isLogin" class="full-width">
            <div class="input-wrapper">
              <label>登录身份</label>
              <div class="role-selector">
                <div
                  v-for="r in roles"
                  :key="r.value"
                  class="role-option"
                  :class="{ active: form.role === r.value }"
                  @click="form.role = r.value"
                >
                  <el-icon v-if="r.value === 'user'"><User /></el-icon>
                  <el-icon v-else><Setting /></el-icon>
                  <span>{{ r.label }}</span>
                </div>
              </div>
            </div>
          </el-form-item>

          <div class="form-options" v-if="isLogin">
            <el-checkbox v-model="form.remember">记住我</el-checkbox>
            <a href="#" class="forgot-link">忘记密码？</a>
          </div>

          <el-form-item>
            <el-button
              type="primary"
              size="large"
              class="submit-btn"
              :loading="loading"
              @click="handleSubmit"
            >
              <span class="btn-text">{{ isLogin ? '登 录' : '注 册' }}</span>
              <div class="btn-shimmer"></div>
            </el-button>
          </el-form-item>
        </el-form>

        <div class="form-footer">
          <p>
            还没有账号？
            <router-link to="/register">立即注册</router-link>
          </p>
        </div>
      </div>
    </div>

    <!-- 底部版权 -->
    <div class="page-footer">
      <p>© 2026 校园失物招领系统 · 毕业设计项目</p>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock, Setting } from '@element-plus/icons-vue'
import { login, register } from '@/api/auth'
import { useUserStore } from '@/store/user'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref(null)
const loading = ref(false)
const isLogin = ref(true)

const roles = [
  { value: 'user', label: '普通用户' },
  { value: 'admin', label: '管理员' },
]

const form = reactive({
  username: '',
  nickname: '',
  password: '',
  confirmPassword: '',
  role: 'user',
  remember: false,
})

const validateConfirmPass = (rule, value, callback) => {
  if (!isLogin.value && value !== form.password) {
    callback(new Error('两次输入密码不一致'))
  } else {
    callback()
  }
}

const rules = computed(() => ({
  nickname: [{ required: !isLogin.value, message: '请输入昵称', trigger: 'blur' }],
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6位', trigger: 'blur' },
  ],
  confirmPassword: [
    { required: !isLogin.value, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPass, trigger: 'blur' },
  ],
}))

const toggleMode = () => {
  isLogin.value = !isLogin.value
  if (formRef.value && typeof formRef.value.resetFields === 'function') {
    formRef.value.resetFields()
  } else {
    form.username = ''
    form.nickname = ''
    form.password = ''
    form.confirmPassword = ''
    form.role = 'user'
    form.remember = false
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    if (isLogin.value) {
      const res = await login({
        username: form.username,
        password: form.password,
        role: form.role,
      })
      userStore.setToken(res.token)
      userStore.setUserInfo(res.userInfo)
      ElMessage.success('登录成功')
      // 管理员直接跳转到管理后台
      if (res.userInfo?.role === 'admin') {
        router.push('/admin')
      } else {
        router.push('/home')
      }
    } else {
      await register({
        username: form.username,
        nickname: form.nickname,
        password: form.password,
      })
      ElMessage.success('注册成功，请登录')
      isLogin.value = true
      form.password = ''
      form.confirmPassword = ''
    }
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
/* ========== 全屏页面容器 ========== */
.auth-page {
  position: relative;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

/* ========== 全屏背景层 ========== */
.bg-layer {
  position: fixed;
  inset: 0;
  z-index: 0;
}

/* 动态渐变背景 */
.bg-gradient {
  position: absolute;
  inset: 0;
  background: linear-gradient(-45deg, #1a237e, #1565c0, #0288d1, #1e88e5, #3949ab);
  background-size: 400% 400%;
  animation: gradientFlow 12s ease infinite;
}

@keyframes gradientFlow {
  0%   { background-position: 0% 50%; }
  50%  { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

/* 网格纹理 */
.bg-pattern {
  position: absolute;
  inset: 0;
  opacity: 0.06;
  background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.5'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
}

/* ========== 浮动装饰元素 ========== */
.floating-shapes {
  position: absolute;
  inset: 0;
  overflow: hidden;
  pointer-events: none;
}

.shape {
  position: absolute;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.06);
  backdrop-filter: blur(2px);
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.shape-1 {
  width: 300px; height: 300px;
  top: -80px; right: -60px;
  animation: float1 20s ease-in-out infinite;
}
.shape-2 {
  width: 200px; height: 200px;
  bottom: -40px; left: -40px;
  animation: float2 18s ease-in-out infinite;
}
.shape-3 {
  width: 120px; height: 120px;
  top: 30%; left: 8%;
  animation: float3 15s ease-in-out infinite;
}
.shape-4 {
  width: 80px; height: 80px;
  top: 15%; right: 20%;
  border-radius: 20%;
  animation: float1 22s ease-in-out infinite reverse;
}
.shape-5 {
  width: 160px; height: 160px;
  bottom: 15%; right: 10%;
  animation: float2 25s ease-in-out infinite;
}
.shape-6 {
  width: 60px; height: 60px;
  top: 60%; left: 25%;
  border-radius: 30%;
  animation: float3 17s ease-in-out infinite reverse;
}

@keyframes float1 {
  0%, 100% { transform: translate(0, 0) rotate(0deg); }
  25%  { transform: translate(30px, -40px) rotate(5deg); }
  50%  { transform: translate(-20px, 20px) rotate(-3deg); }
  75%  { transform: translate(15px, 35px) rotate(4deg); }
}
@keyframes float2 {
  0%, 100% { transform: translate(0, 0) rotate(0deg); }
  33%  { transform: translate(-30px, -25px) rotate(-4deg); }
  66%  { transform: translate(25px, 15px) rotate(6deg); }
}
@keyframes float3 {
  0%, 100% { transform: translate(0, 0) scale(1); }
  50%  { transform: translate(20px, -30px) scale(1.1); }
}

/* ========== 品牌信息区域（放大丰富版） ========== */
.brand-area {
  position: relative;
  z-index: 1;
  text-align: center;
  color: white;
  margin-bottom: 28px;
  animation: fadeInDown 0.8s ease;
}

@keyframes fadeInDown {
  from { opacity: 0; transform: translateY(-30px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* 品牌图标（放大） */
.brand-icon {
  width: 88px;
  height: 88px;
  margin: 0 auto 20px;
  background: rgba(255, 255, 255, 0.12);
  backdrop-filter: blur(12px);
  border-radius: 22px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(255, 255, 255, 0.2);
  animation: breathGlow 3s ease-in-out infinite;
}

@keyframes breathGlow {
  0%, 100% { box-shadow: 0 0 20px rgba(255, 255, 255, 0.1); }
  50%      { box-shadow: 0 0 40px rgba(255, 255, 255, 0.25), 0 0 60px rgba(100, 180, 255, 0.15); }
}

.brand-icon svg {
  width: 44px;
  height: 44px;
  color: white;
}

/* 品牌标题（放大） */
.brand-title {
  font-size: 40px;
  font-weight: 700;
  margin-bottom: 10px;
  letter-spacing: 4px;
  text-shadow: 0 2px 16px rgba(0, 0, 0, 0.2);
}

/* 副标题 */
.brand-slogan {
  font-size: 20px;
  opacity: 0.9;
  font-weight: 300;
  letter-spacing: 2px;
  margin-bottom: 12px;
}

/* 描述段落 */
.brand-desc {
  font-size: 14px;
  line-height: 1.8;
  color: rgba(255, 255, 255, 0.7);
  max-width: 500px;
  margin: 0 auto;
}

/* 数据统计行 */
.stats-row {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 32px;
  margin-top: 28px;
  margin-bottom: 24px;
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.stat-num {
  font-size: 28px;
  font-weight: 700;
  color: white;
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.stat-label {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.65);
  letter-spacing: 1px;
}

.stat-divider {
  width: 1px;
  height: 36px;
  background: rgba(255, 255, 255, 0.2);
}

/* 特性标签 */
.features {
  display: flex;
  justify-content: center;
  gap: 16px;
}

.feature-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 18px;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(8px);
  border-radius: 14px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  transition: all 0.3s ease;
}

.feature-item:hover {
  background: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
}

.feature-dot {
  width: 34px;
  height: 34px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  flex-shrink: 0;
}

.feature-dot svg {
  width: 18px;
  height: 18px;
  color: rgba(255, 255, 255, 0.9);
}

/* 特性文本（双行） */
.feature-text {
  display: flex;
  flex-direction: column;
  text-align: left;
}

.feature-name {
  font-size: 13px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.95);
}

.feature-sub {
  font-size: 11px;
  color: rgba(255, 255, 255, 0.55);
  margin-top: 2px;
}

/* ========== 登录卡片（横向紧凑布局） ========== */
.card-wrapper {
  position: relative;
  z-index: 2;
  width: 100%;
  max-width: 640px;
  padding: 0 24px;
  animation: fadeInUp 0.8s ease 0.2s both;
}

@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(30px); }
  to   { opacity: 1; transform: translateY(0); }
}

.form-card {
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  padding: 20px 28px;
  box-shadow:
    0 20px 60px rgba(0, 0, 0, 0.15),
    0 0 0 1px rgba(255, 255, 255, 0.3) inset;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.form-card:hover {
  transform: translateY(-2px);
  box-shadow:
    0 24px 70px rgba(0, 0, 0, 0.2),
    0 0 0 1px rgba(255, 255, 255, 0.3) inset;
}

.form-header {
  text-align: center;
  margin-bottom: 16px;
}

.form-header h2 {
  font-size: 20px;
  font-weight: 700;
  color: #1E293B;
  margin-bottom: 2px;
}

.form-header p {
  font-size: 13px;
  color: #94A3B8;
}

/* ========== 表单 CSS Grid 两列布局 ========== */
.auth-form {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px 20px;
}

/* 按钮行和选项行占满两列 */
.auth-form > :deep(.el-form-item:last-child) {
  grid-column: 1 / -1;
}

/* 表单项紧凑间距 */
.auth-form > :deep(.el-form-item) {
  margin-bottom: 0;
}

/* 记住我/忘记密码行占满两列 */
.form-options {
  grid-column: 1 / -1;
}

/* 全宽表单项横跨两列 */
:deep(.el-form-item.full-width) {
  grid-column: 1 / -1;
}

/* ========== 表单输入框（紧凑版） ========== */
.input-wrapper {
  margin-bottom: 0;
}

.input-wrapper label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  color: #475569;
  margin-bottom: 4px;
}

:deep(.el-input__wrapper) {
  border-radius: 10px;
  box-shadow: 0 0 0 1px #E2E8F0 inset;
  padding: 2px 12px;
  transition: all 0.3s ease;
  background: rgba(248, 250, 252, 0.8);
}

:deep(.el-input__wrapper:hover) {
  box-shadow: 0 0 0 1px #93C5FD inset;
  background: white;
}

:deep(.el-input__wrapper.is-focus) {
  box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.25) inset;
  background: white;
}

:deep(.el-input__inner) {
  height: 36px;
  font-size: 13px;
}

:deep(.el-input__prefix .el-icon) {
  transition: color 0.3s ease;
}

:deep(.el-input__wrapper.is-focus .el-input__prefix .el-icon) {
  color: #2563EB;
}

/* ========== 角色选择器 ========== */
.role-selector {
  display: flex;
  gap: 8px;
}

.role-option {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  padding: 7px 10px;
  border: 1.5px solid #E2E8F0;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  background: rgba(248, 250, 252, 0.6);
  white-space: nowrap;
}

.role-option:hover {
  border-color: #93C5FD;
  background: rgba(239, 246, 255, 0.8);
}

.role-option.active {
  border-color: #2563EB;
  background: rgba(37, 99, 235, 0.06);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
}

.role-option .el-icon {
  font-size: 16px;
  color: #94A3B8;
  transition: color 0.3s ease;
}

.role-option.active .el-icon {
  color: #2563EB;
}

.role-option span {
  font-size: 13px;
  font-weight: 600;
  color: #64748B;
  transition: color 0.3s ease;
}

.role-option.active span {
  color: #2563EB;
}

/* ========== 表单选项（记住我 / 忘记密码） ========== */
.form-options {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  margin-bottom: 12px;
}

.forgot-link {
  font-size: 12px;
  color: #2563EB;
  text-decoration: none;
  font-weight: 500;
  transition: opacity 0.2s ease;
}

.forgot-link:hover {
  opacity: 0.8;
  text-decoration: underline;
}

/* ========== 登录按钮（带光效，紧凑） ========== */
.submit-btn {
  position: relative;
  width: 100%;
  height: 42px;
  border-radius: 10px;
  font-size: 15px;
  font-weight: 600;
  background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 50%, #1E40AF 100%);
  border: none;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35);
  transition: all 0.3s ease;
  overflow: hidden;
}

.submit-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(37, 99, 235, 0.4);
}

.submit-btn:active {
  transform: translateY(0);
}

.btn-text {
  position: relative;
  z-index: 1;
}

/* 按钮光效扫过动画 */
.btn-shimmer {
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(
    90deg,
    transparent 0%,
    rgba(255, 255, 255, 0.2) 50%,
    transparent 100%
  );
  animation: shimmer 3s ease-in-out infinite;
}

@keyframes shimmer {
  0%   { left: -100%; }
  100% { left: 200%; }
}

/* ========== 底部切换 ========== */
.form-footer {
  text-align: center;
  margin-top: 14px;
  padding-top: 14px;
  border-top: 1px solid #F1F5F9;
}

.form-footer p {
  font-size: 13px;
  color: #94A3B8;
}

.form-footer a {
  color: #2563EB;
  font-weight: 600;
  text-decoration: none;
  transition: opacity 0.2s ease;
}

.form-footer a:hover {
  text-decoration: underline;
}

/* ========== 页面底部版权 ========== */
.page-footer {
  position: relative;
  z-index: 1;
  margin-top: 20px;
  animation: fadeInUp 0.8s ease 0.4s both;
}

.page-footer p {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.5);
  letter-spacing: 0.5px;
}

/* ========== 响应式 ========== */
@media (max-width: 768px) {
  .brand-title {
    font-size: 28px;
    letter-spacing: 2px;
  }

  .brand-slogan {
    font-size: 16px;
  }

  .brand-desc {
    font-size: 13px;
  }

  .stats-row {
    gap: 20px;
  }

  .stat-num {
    font-size: 22px;
  }

  .features {
    flex-direction: column;
    align-items: center;
    gap: 8px;
  }

  .card-wrapper {
    max-width: 440px;
    padding: 0 16px;
  }

  /* 小屏改回单列 */
  .auth-form > :deep(.el-form-item) {
    flex: 1 1 100%;
    min-width: unset;
  }

  .form-card {
    padding: 24px 20px;
  }

  .form-header h2 {
    font-size: 20px;
  }
}
</style>
