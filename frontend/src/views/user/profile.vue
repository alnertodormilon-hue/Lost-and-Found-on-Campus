<template>
  <div class="profile-page">
    <!-- 头部信息卡 -->
    <div class="profile-header">
      <div class="header-content">
        <div class="avatar-section">
          <div class="avatar-wrapper">
            <el-avatar :size="100" :src="userStore.userInfo?.avatar" />
            <div class="avatar-edit" @click="handleAvatarEdit">
              <el-icon><Camera /></el-icon>
            </div>
          </div>
          <div class="user-info">
            <h2>{{ userStore.userInfo?.nickname }}</h2>
            <p class="user-id">@{{ userStore.userInfo?.username }}</p>
            <div class="user-badge" :class="userStore.isAdmin ? 'admin' : 'user'">
              {{ userStore.isAdmin ? '管理员' : '普通用户' }}
            </div>
          </div>
        </div>
        <el-button type="primary" @click="scrollToEdit">
          <el-icon><Edit /></el-icon>
          编辑资料
        </el-button>
      </div>
    </div>

    <div class="profile-content">
      <el-row :gutter="24">
        <!-- 左侧：统计和菜单 -->
        <el-col :xs="24" :lg="8">
          <div class="left-column">
            <!-- 统计卡片 -->
            <div class="stats-card">
              <div class="stat-item">
                <div class="stat-icon blue">
                  <el-icon><Document /></el-icon>
                </div>
                <div class="stat-info">
                  <span class="stat-value">{{ stats.total }}</span>
                  <span class="stat-label">总发布</span>
                </div>
              </div>
              <div class="stat-item">
                <div class="stat-icon green">
                  <el-icon><CircleCheck /></el-icon>
                </div>
                <div class="stat-info">
                  <span class="stat-value">{{ stats.resolved }}</span>
                  <span class="stat-label">已解决</span>
                </div>
              </div>
              <div class="stat-item">
                <div class="stat-icon orange">
                  <el-icon><Timer /></el-icon>
                </div>
                <div class="stat-info">
                  <span class="stat-value">{{ stats.pending }}</span>
                  <span class="stat-label">进行中</span>
                </div>
              </div>
              <div class="stat-item">
                <div class="stat-icon purple">
                  <el-icon><TrendCharts /></el-icon>
                </div>
                <div class="stat-info">
                  <span class="stat-value">{{ stats.rate }}%</span>
                  <span class="stat-label">成功率</span>
                </div>
              </div>
            </div>

            <!-- 快捷菜单 -->
            <div class="menu-card">
              <div class="menu-item" @click="$router.push('/my-posts')">
                <el-icon><Document /></el-icon>
                <span>我的发布</span>
                <el-icon class="arrow"><ArrowRight /></el-icon>
              </div>
              <div class="menu-item" @click="$router.push('/notifications')">
                <el-icon><Bell /></el-icon>
                <span>消息通知</span>
                <el-badge :value="userStore.unreadCount" v-if="userStore.unreadCount > 0" />
                <el-icon v-else class="arrow"><ArrowRight /></el-icon>
              </div>
            </div>
          </div>
        </el-col>

        <!-- 右侧：编辑表单 -->
        <el-col :xs="24" :lg="16">
          <div class="form-card" ref="editSection">
            <h3 class="form-title">编辑资料</h3>
            
            <el-form
              ref="formRef"
              :model="form"
              :rules="rules"
              label-position="top"
            >
              <el-row :gutter="16">
                <el-col :span="12">
                  <el-form-item label="昵称" prop="nickname">
                    <el-input v-model="form.nickname" placeholder="设置昵称" />
                  </el-form-item>
                </el-col>
                <el-col :span="12">
                  <el-form-item label="手机号" prop="phone">
                    <el-input v-model="form.phone" placeholder="绑定手机号" />
                  </el-form-item>
                </el-col>
              </el-row>

              <el-form-item label="邮箱" prop="email">
                <el-input v-model="form.email" placeholder="绑定邮箱地址" />
              </el-form-item>

              <el-form-item label="个人简介" prop="bio">
                <el-input
                  v-model="form.bio"
                  type="textarea"
                  :rows="4"
                  placeholder="介绍一下自己..."
                  maxlength="200"
                  show-word-limit
                />
              </el-form-item>

              <div class="section-divider">
                <span>修改密码</span>
              </div>

              <el-form-item label="当前密码">
                <el-input type="password" placeholder="请输入当前密码" show-password />
              </el-form-item>

              <el-row :gutter="16">
                <el-col :span="12">
                  <el-form-item label="新密码">
                    <el-input type="password" placeholder="设置新密码" show-password />
                  </el-form-item>
                </el-col>
                <el-col :span="12">
                  <el-form-item label="确认新密码">
                    <el-input type="password" placeholder="再次输入新密码" show-password />
                  </el-form-item>
                </el-col>
              </el-row>

              <div class="form-actions">
                <el-button type="primary" size="large" @click="handleSave" :loading="loading">
                  <el-icon><Check /></el-icon>
                  保存修改
                </el-button>
              </div>
            </el-form>
          </div>
        </el-col>
      </el-row>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/store/user'
import { updateProfile, getUserStats } from '@/api/user'
import { Camera, Edit, Document, CircleCheck, Timer, TrendCharts, 
         ArrowRight, Bell, Check } from '@element-plus/icons-vue'

const userStore = useUserStore()
const formRef = ref(null)
const editSection = ref(null)
const loading = ref(false)

const stats = reactive({
  total: 0,
  resolved: 0,
  pending: 0,
  rate: 0,
})

const fetchStats = async () => {
  try {
    const res = await getUserStats()
    if (res) {
      stats.total = res.total || 0
      stats.resolved = res.resolved || 0
      stats.pending = res.pending || 0
      stats.rate = res.rate || 0
    }
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

const form = reactive({
  nickname: '',
  phone: '',
  email: '',
  bio: '',
})

const rules = {
  nickname: [
    { required: true, message: '请输入昵称', trigger: 'blur' },
    { min: 2, max: 20, message: '长度在 2 到 20 个字符', trigger: 'blur' },
  ],
  email: [
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' },
  ],
}

const handleAvatarEdit = () => {
  ElMessage.info('头像上传功能开发中')
}

const scrollToEdit = () => {
  editSection.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const handleSave = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await updateProfile(form)
    userStore.setUserInfo({ ...userStore.userInfo, ...form })
    ElMessage.success('保存成功')
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  if (userStore.userInfo) {
    form.nickname = userStore.userInfo.nickname || ''
  }
  fetchStats()
})
</script>

<style scoped>
.profile-page {
  max-width: 1000px;
  margin: 0 auto;
}

/* 头部 */
.profile-header {
  background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
  border-radius: 16px;
  padding: 32px;
  margin-bottom: 24px;
  color: white;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
}

.avatar-section {
  display: flex;
  align-items: center;
  gap: 24px;
}

.avatar-wrapper {
  position: relative;
}

.avatar-wrapper .el-avatar {
  border: 4px solid rgba(255, 255, 255, 0.3);
}

.avatar-edit {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 32px;
  height: 32px;
  background: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #374151;
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  transition: all 0.2s ease;
}

.avatar-edit:hover {
  transform: scale(1.1);
}

.user-info h2 {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 4px;
}

.user-id {
  font-size: 14px;
  opacity: 0.8;
  margin-bottom: 8px;
}

.user-badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.user-badge.admin {
  background: rgba(239, 68, 68, 0.2);
  color: #FECACA;
}

.user-badge.user {
  background: rgba(255, 255, 255, 0.2);
  color: white;
}

/* 左侧栏 */
.left-column {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.stats-card {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  background: white;
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: #F9FAFB;
  border-radius: 12px;
}

.stat-icon {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
}

.stat-icon.blue {
  background: #EFF6FF;
  color: #2563EB;
}

.stat-icon.green {
  background: #F0FDF4;
  color: #10B981;
}

.stat-icon.orange {
  background: #FFF7ED;
  color: #F97316;
}

.stat-icon.purple {
  background: #FAF5FF;
  color: #9333EA;
}

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-value {
  font-size: 20px;
  font-weight: 700;
  color: #1E293B;
}

.stat-label {
  font-size: 12px;
  color: #9CA3AF;
}

.menu-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 20px;
  cursor: pointer;
  transition: all 0.2s ease;
  border-bottom: 1px solid #F3F4F6;
}

.menu-item:last-child {
  border-bottom: none;
}

.menu-item:hover {
  background: #F9FAFB;
}

.menu-item .el-icon {
  font-size: 18px;
  color: #6B7280;
}

.menu-item span {
  flex: 1;
  font-size: 14px;
  color: #374151;
}

.menu-item .arrow {
  font-size: 14px;
  color: #9CA3AF;
}

/* 右侧表单 */
.form-card {
  background: white;
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.form-title {
  font-size: 18px;
  font-weight: 600;
  color: #1E293B;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #E5E7EB;
}

.section-divider {
  display: flex;
  align-items: center;
  margin: 24px 0;
  font-size: 14px;
  font-weight: 500;
  color: #6B7280;
}

.section-divider::before,
.section-divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: #E5E7EB;
}

.section-divider::before {
  margin-right: 16px;
}

.section-divider::after {
  margin-left: 16px;
}

.form-actions {
  margin-top: 24px;
  padding-top: 24px;
  border-top: 1px solid #E5E7EB;
}

.form-actions .el-button {
  padding: 12px 32px;
  background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
  border: none;
}

@media (max-width: 768px) {
  .profile-header {
    padding: 24px;
  }
  
  .header-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
  
  .avatar-section {
    flex-direction: column;
    text-align: center;
  }
  
  .stats-card {
    grid-template-columns: 1fr;
  }
}
</style>
