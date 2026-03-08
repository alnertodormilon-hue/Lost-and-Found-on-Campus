<template>
  <div class="notifications-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-title">
          <div class="icon-box">
            <el-icon><Bell /></el-icon>
            <span v-if="unreadCount > 0" class="badge">{{ unreadCount }}</span>
          </div>
          <div>
            <h1>消息中心</h1>
            <p>查看系统通知和匹配提醒</p>
          </div>
        </div>
        <div class="header-actions">
          <el-button type="primary" :disabled="unreadCount === 0" @click="markAllRead">
            <el-icon><Check /></el-icon>
            全部已读
          </el-button>
        </div>
      </div>
    </div>

    <div class="notifications-list" v-if="notificationList.length">
      <div
        v-for="item in notificationList"
        :key="item.id"
        class="notification-item"
        :class="{ unread: !item.isRead, [item.type]: true }"
        @click="readNotification(item)"
      >
        <div class="item-icon">
          <div class="icon-bg" :class="item.type">
            <el-icon v-if="item.type === 'match'"><Connection /></el-icon>
            <el-icon v-else-if="item.type === 'audit'"><CircleCheck /></el-icon>
            <el-icon v-else><Bell /></el-icon>
          </div>
        </div>

        <div class="item-content">
          <div class="item-header">
            <h4>{{ item.title }}</h4>
            <span class="item-time">{{ getRelativeTime(item.createdAt) }}</span>
          </div>
          <p class="item-desc">{{ item.content }}</p>
        </div>

        <div class="item-status">
          <span v-if="!item.isRead" class="unread-dot"></span>
        </div>
      </div>
    </div>

    <el-empty v-else description="暂无消息通知">
      <el-button type="primary" @click="$router.push('/home')">去首页逛逛</el-button>
    </el-empty>
    <!-- 聊天弹窗 -->
    <ChatDialog
      v-model="chatVisible"
      :other-user-id="chatTarget.otherId"
      :other-name="chatTarget.otherName"
      :other-avatar="chatTarget.otherAvatar"
      :item-id="chatTarget.itemId"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Bell, Check, Connection, CircleCheck, ChatDotRound } from '@element-plus/icons-vue'
import { useUserStore } from '@/store/user'
import { getNotifications, markNotificationsRead } from '@/api/user'
import { getRelativeTime } from '@/utils/common'
import ChatDialog from '@/components/ChatDialog.vue'

const router = useRouter()
const userStore = useUserStore()
const notificationList = ref([])

// 聊天弹窗相关状态
const chatVisible = ref(false)
const chatTarget = ref({
  otherId: null,
  otherName: '对方',
  otherAvatar: '',
  itemId: null,
})

const unreadCount = computed(() => {
  return notificationList.value.filter(item => !item.isRead).length
})

const fetchNotifications = async () => {
  try {
    const res = await getNotifications()
    notificationList.value = res
  } catch (error) {
    console.error(error)
  }
}

const readNotification = (item) => {
  item.isRead = true
  // 根据通知类型进行相应页面跳转或弹窗操作
  if (item.type === 'message' || item.type === 'private_message') {
    // relatedId 存储了发送方用户的ID
    if (item.relatedId) {
      chatTarget.value.otherId = item.relatedId
      chatVisible.value = true
    } else {
      ElMessage.warning('无法获取联系人信息')
    }
  } else if (item.relatedId) {
    // 如果是匹配提醒或其他带有相关物品ID的通知，跳转到物品详情页
    router.push(`/detail/${item.relatedId}`)
  }
}

const markAllRead = async () => {
  try {
    await markNotificationsRead()
    notificationList.value.forEach(item => {
      item.isRead = true
    })
    ElMessage.success('已全部标记为已读')
  } catch (error) {
    console.error(error)
  }
}

onMounted(() => {
  fetchNotifications()
})
</script>

<style scoped>
.notifications-page {
  max-width: 800px;
  margin: 0 auto;
}

.page-header {
  background: white;
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 16px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-title {
  display: flex;
  align-items: center;
  gap: 16px;
}

.icon-box {
  position: relative;
  width: 56px;
  height: 56px;
  background: linear-gradient(135deg, #F093FB 0%, #F5576C 100%);
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  color: white;
}

.badge {
  position: absolute;
  top: -4px;
  right: -4px;
  width: 20px;
  height: 20px;
  background: #EF4444;
  border-radius: 50%;
  font-size: 11px;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px solid white;
}

.header-title h1 {
  font-size: 20px;
  font-weight: 700;
  color: #1E293B;
  margin-bottom: 4px;
}

.header-title p {
  font-size: 14px;
  color: #9CA3AF;
}

.notifications-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.notification-item {
  display: flex;
  gap: 16px;
  padding: 20px;
  background: white;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.notification-item:hover {
  transform: translateX(4px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.notification-item.unread {
  background: linear-gradient(135deg, #EFF6FF 0%, #FFFFFF 100%);
  border-left: 3px solid #2563EB;
}

.item-icon {
  flex-shrink: 0;
}

.icon-bg {
  width: 44px;
  height: 44px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
}

.icon-bg.match {
  background: #F0FDF4;
  color: #10B981;
}

.icon-bg.audit {
  background: #FFF7ED;
  color: #F97316;
}

.icon-bg.system {
  background: #EFF6FF;
  color: #2563EB;
}

.item-content {
  flex: 1;
  min-width: 0;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 6px;
}

.item-header h4 {
  font-size: 15px;
  font-weight: 600;
  color: #1E293B;
  margin: 0;
}

.item-time {
  font-size: 12px;
  color: #9CA3AF;
  white-space: nowrap;
}

.item-desc {
  font-size: 14px;
  color: #6B7280;
  line-height: 1.5;
  margin: 0;
}

.item-status {
  display: flex;
  align-items: center;
  flex-shrink: 0;
}

.unread-dot {
  width: 8px;
  height: 8px;
  background: #2563EB;
  border-radius: 50%;
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    gap: 16px;
    align-items: flex-start;
  }
}
</style>
