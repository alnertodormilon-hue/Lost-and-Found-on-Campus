<template>
  <div class="auth-page">
    <!-- 全屏背景（与登录页一致） -->
    <div class="bg-layer">
      <div class="bg-gradient"></div>
      <div class="bg-pattern"></div>
      <div class="floating-shapes">
        <div class="shape shape-1"></div>
        <div class="shape shape-2"></div>
        <div class="shape shape-3"></div>
        <div class="shape shape-4"></div>
        <div class="shape shape-5"></div>
        <div class="shape shape-6"></div>
      </div>
    </div>

    <!-- 品牌标题区域 -->
    <div class="brand-area">
      <div class="brand-icon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"/>
        </svg>
      </div>
      <h1 class="brand-title">校园失物招领</h1>
      <p class="brand-slogan">加入社区，让失物找到回家的路</p>
    </div>

    <!-- 注册卡片 -->
    <div class="card-wrapper">
      <div class="form-card">
        <div class="form-header">
          <h2>创建账号</h2>
          <p>填写以下信息完成注册</p>
        </div>

        <el-form
          ref="formRef"
          :model="form"
          :rules="rules"
          class="auth-form"
          @keyup.enter="handleRegister"
        >
          <!-- 用户名 + 昵称 -->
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

          <el-form-item prop="nickname">
            <div class="input-wrapper">
              <label>昵称</label>
              <el-input
                v-model="form.nickname"
                placeholder="请输入昵称"
                size="large"
                :prefix-icon="UserFilled"
              />
            </div>
          </el-form-item>

          <!-- 密码 + 确认密码 -->
          <el-form-item prop="password">
            <div class="input-wrapper">
              <label>密码</label>
              <el-input
                v-model="form.password"
                type="password"
                placeholder="设置密码（至少6位）"
                size="large"
                show-password
                :prefix-icon="Lock"
              />
            </div>
          </el-form-item>

          <el-form-item prop="confirmPassword">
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

          <!-- 注册身份选择（横跨两列） -->
          <el-form-item prop="role" class="full-width">
            <div class="input-wrapper">
              <label>注册身份</label>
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

          <!-- 管理员邀请码（选择管理员时显示） -->
          <el-form-item v-if="form.role === 'admin'" prop="inviteCode" class="full-width">
            <div class="input-wrapper">
              <label>
                管理员邀请码
                <el-tooltip content="请联系系统管理员获取邀请码" placement="top">
                  <el-icon class="help-icon"><QuestionFilled /></el-icon>
                </el-tooltip>
              </label>
              <el-input
                v-model="form.inviteCode"
                placeholder="请输入管理员邀请码"
                size="large"
                :prefix-icon="Key"
              />
            </div>
          </el-form-item>

          <!-- 注册按钮 -->
          <el-form-item class="full-width">
            <el-button
              type="primary"
              size="large"
              class="submit-btn"
              :loading="loading"
              @click="handleRegister"
            >
              <span class="btn-text">注 册</span>
              <div class="btn-shimmer"></div>
            </el-button>
          </el-form-item>
        </el-form>

        <div class="form-footer">
          <p>
            已有账号？
            <router-link to="/login">返回登录</router-link>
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
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, UserFilled, Lock, Setting, Key, QuestionFilled } from '@element-plus/icons-vue'
import { register } from '@/api/auth'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)

// 表单数据
const form = reactive({
  username: '',
  nickname: '',
  password: '',
  confirmPassword: '',
  role: 'user',
  inviteCode: '',
})

// 身份选项
const roles = [
  { value: 'user', label: '普通用户' },
  { value: 'admin', label: '管理员' },
]

// 确认密码校验
const validateConfirmPass = (rule, value, callback) => {
  if (value !== form.password) {
    callback(new Error('两次输入密码不一致'))
  } else {
    callback()
  }
}

// 邀请码校验
const validateInviteCode = (rule, value, callback) => {
  if (form.role === 'admin' && !value) {
    callback(new Error('请输入管理员邀请码'))
  } else {
    callback()
  }
}

// 表单校验规则
const rules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '长度在 3 到 20 个字符', trigger: 'blur' },
  ],
  nickname: [
    { required: true, message: '请输入昵称', trigger: 'blur' },
    { min: 2, max: 20, message: '长度在 2 到 20 个字符', trigger: 'blur' },
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6位', trigger: 'blur' },
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPass, trigger: 'blur' },
  ],
  inviteCode: [
    { validator: validateInviteCode, trigger: 'blur' },
  ],
}

// 提交注册
const handleRegister = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await register({
      username: form.username,
      nickname: form.nickname,
      password: form.password,
      role: form.role,
      inviteCode: form.inviteCode,
    })
    ElMessage.success('注册成功，请登录')
    router.push('/login')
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

/* ========== 全屏背景层（与登录页完全一致） ========== */
.bg-layer {
  position: fixed;
  inset: 0;
  z-index: 0;
}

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

.bg-pattern {
  position: absolute;
  inset: 0;
  opacity: 0.06;
  background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.5'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
}

/* ========== 浮动装饰 ========== */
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

.shape-1 { width: 300px; height: 300px; top: -80px; right: -60px; animation: float1 20s ease-in-out infinite; }
.shape-2 { width: 200px; height: 200px; bottom: -40px; left: -40px; animation: float2 18s ease-in-out infinite; }
.shape-3 { width: 120px; height: 120px; top: 30%; left: 8%; animation: float3 15s ease-in-out infinite; }
.shape-4 { width: 80px; height: 80px; top: 15%; right: 20%; border-radius: 20%; animation: float1 22s ease-in-out infinite reverse; }
.shape-5 { width: 160px; height: 160px; bottom: 15%; right: 10%; animation: float2 25s ease-in-out infinite; }
.shape-6 { width: 60px; height: 60px; top: 60%; left: 25%; border-radius: 30%; animation: float3 17s ease-in-out infinite reverse; }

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

/* ========== 品牌区域 ========== */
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

.brand-icon {
  width: 72px;
  height: 72px;
  margin: 0 auto 16px;
  background: rgba(255, 255, 255, 0.12);
  backdrop-filter: blur(12px);
  border-radius: 20px;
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
  width: 36px;
  height: 36px;
  color: white;
}

.brand-title {
  font-size: 34px;
  font-weight: 700;
  margin-bottom: 8px;
  letter-spacing: 4px;
  text-shadow: 0 2px 16px rgba(0, 0, 0, 0.2);
}

.brand-slogan {
  font-size: 16px;
  opacity: 0.85;
  font-weight: 300;
  letter-spacing: 2px;
}

/* ========== 注册卡片 ========== */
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
  padding: 24px 28px;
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

.auth-form > :deep(.el-form-item) {
  margin-bottom: 0;
}

/* 全宽项横跨两列 */
:deep(.el-form-item.full-width) {
  grid-column: 1 / -1;
}

/* 按钮行也占满两列 */
.auth-form > :deep(.el-form-item:last-child) {
  grid-column: 1 / -1;
}

/* ========== 输入框样式（与登录页一致） ========== */
.input-wrapper {
  margin-bottom: 0;
}

.input-wrapper label {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  font-weight: 600;
  color: #475569;
  margin-bottom: 4px;
}

.help-icon {
  font-size: 14px;
  color: #94A3B8;
  cursor: help;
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

/* ========== 角色选择器（与登录页一致） ========== */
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

/* ========== 注册按钮（与登录页一致） ========== */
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

.btn-shimmer {
  position: absolute;
  top: 0;
  left: -100%;
  width: 60%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
  animation: shimmer 3s ease-in-out infinite;
}

@keyframes shimmer {
  0%   { left: -100%; }
  100% { left: 200%; }
}

/* ========== 底部链接 ========== */
.form-footer {
  text-align: center;
  margin-top: 16px;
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
  opacity: 0.8;
  text-decoration: underline;
}

/* ========== 底部版权 ========== */
.page-footer {
  position: relative;
  z-index: 1;
  text-align: center;
  margin-top: 24px;
}

.page-footer p {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.5);
}

/* ========== 响应式 ========== */
@media (max-width: 640px) {
  .auth-form {
    grid-template-columns: 1fr;
  }
  .card-wrapper {
    max-width: 420px;
  }
}
</style>
