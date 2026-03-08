<template>
  <div class="layout">
    <!-- 顶部导航 -->
    <header class="header">
      <div class="header-container">
        <div class="header-left">
          <div class="logo" @click="$router.push('/home')">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"/>
            </svg>
            <span>校园失物招领</span>
          </div>
          
          <nav class="nav">
            <router-link to="/home" class="nav-item" active-class="active">首页</router-link>
            <router-link to="/lobby" class="nav-item" active-class="active">大厅</router-link>
            <router-link to="/post/lost" class="nav-item" active-class="active">寻物</router-link>
            <router-link to="/post/found" class="nav-item" active-class="active">招领</router-link>
          </nav>
        </div>

        <div class="header-right">
          <el-button circle class="icon-btn" @click="appStore.toggleTheme">
            <el-icon v-if="appStore.isDark"><Sunny /></el-icon>
            <el-icon v-else><Moon /></el-icon>
          </el-button>

          <template v-if="userStore.isLogin">
            <el-badge :value="userStore.unreadCount" :hidden="userStore.unreadCount === 0" class="notice-badge">
              <el-button circle class="icon-btn" @click="$router.push('/notifications')">
                <el-icon><Bell /></el-icon>
              </el-button>
            </el-badge>

            <el-dropdown @command="handleCommand" placement="bottom-end">
              <div class="user-menu">
                <el-avatar :size="32" :src="userStore.userInfo?.avatar">
                  <el-icon><User /></el-icon>
                </el-avatar>
                <span class="user-name">{{ userStore.userInfo?.nickname }}</span>
                <el-icon><ArrowDown /></el-icon>
              </div>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="profile">
                    <el-icon><User /></el-icon>个人中心
                  </el-dropdown-item>
                  <el-dropdown-item command="my-posts">
                    <el-icon><Document /></el-icon>我的发布
                  </el-dropdown-item>
                  <el-dropdown-item v-if="userStore.isAdmin" command="admin">
                    <el-icon><Setting /></el-icon>管理后台
                  </el-dropdown-item>
                  <el-dropdown-item divided command="logout">
                    <el-icon><SwitchButton /></el-icon>退出登录
                  </el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
        </div>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="main">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>

    <!-- 底部 -->
    <footer class="footer">
      <p>© 2026 校园失物招领系统 · 毕业设计项目</p>
    </footer>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ElMessageBox, ElMessage } from 'element-plus'
import { Sunny, Moon, Bell, User, ArrowDown, Document, Setting, SwitchButton } from '@element-plus/icons-vue'
import { useUserStore } from '@/store/user'
import { useAppStore } from '@/store/app'

const router = useRouter()
const userStore = useUserStore()
const appStore = useAppStore()

const handleCommand = (command) => {
  switch (command) {
    case 'profile':
      router.push('/profile')
      break
    case 'my-posts':
      router.push('/my-posts')
      break
    case 'admin':
      router.push('/admin')
      break
    case 'logout':
      ElMessageBox.confirm('确定要退出登录吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }).then(() => {
        userStore.logout()
        ElMessage.success('已退出登录')
        router.push('/login')
      })
      break
  }
}
</script>

<style scoped>
.layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background: #F8FAFC;
}

/* Header */
.header {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid #E5E7EB;
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 40px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 18px;
  font-weight: 700;
  color: #1E293B;
  cursor: pointer;
  transition: opacity 0.2s ease;
}

.logo:hover {
  opacity: 0.8;
}

.logo svg {
  width: 28px;
  height: 28px;
  color: #2563EB;
}

.nav {
  display: flex;
  gap: 8px;
}

.nav-item {
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 15px;
  font-weight: 500;
  color: #64748B;
  text-decoration: none;
  transition: all 0.2s ease;
}

.nav-item:hover {
  color: #374151;
  background: #F3F4F6;
}

.nav-item.active {
  color: #2563EB;
  background: #EFF6FF;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.icon-btn {
  width: 36px;
  height: 36px;
  border: 1px solid #E5E7EB;
  background: white;
  color: #64748B;
  transition: all 0.2s ease;
}

.icon-btn:hover {
  border-color: #2563EB;
  color: #2563EB;
  background: #EFF6FF;
}

.notice-badge :deep(.el-badge__content) {
  top: 4px;
  right: 4px;
}

.user-menu {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 4px 12px 4px 4px;
  border-radius: 20px;
  cursor: pointer;
  transition: background 0.2s ease;
}

.user-menu:hover {
  background: #F3F4F6;
}

.user-name {
  font-size: 14px;
  font-weight: 500;
  color: #374151;
  max-width: 100px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/* Main */
.main {
  flex: 1;
  padding: 24px;
}

/* Footer */
.footer {
  padding: 24px;
  text-align: center;
  border-top: 1px solid #E5E7EB;
  background: white;
}

.footer p {
  font-size: 13px;
  color: #9CA3AF;
}

/* Transitions */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 768px) {
  .header-container {
    padding: 0 16px;
  }
  
  .nav {
    display: none;
  }
  
  .user-name {
    display: none;
  }
}
</style>
