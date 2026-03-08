<template>
  <div class="messages-page">
    <div class="page-header">
      <h2><el-icon><ChatDotRound /></el-icon> 我的私信</h2>
      <p>与其他用户的对话记录</p>
    </div>

    <!-- 会话列表 -->
    <div class="conversation-list" v-loading="loading">
      <div v-if="conversations.length === 0 && !loading" class="empty-state">
        <el-icon :size="64"><ChatDotRound /></el-icon>
        <h3>暂无消息</h3>
        <p>在物品详情页点击"联系失主/拾主"即可发起对话</p>
      </div>

      <div
        v-for="conv in conversations"
        :key="conv.other_id + '-' + conv.item_id"
        class="conversation-item"
        @click="openChat(conv)"
      >
        <el-avatar :size="48" :src="conv.other_avatar">
          {{ conv.other_name?.charAt(0) || '?' }}
        </el-avatar>
        <div class="conv-content">
          <div class="conv-top">
            <span class="conv-name">{{ conv.other_name || '未知用户' }}</span>
            <span class="conv-time">{{ formatTime(conv.last_time) }}</span>
          </div>
          <div class="conv-bottom">
            <span class="conv-last-msg">{{ conv.last_content }}</span>
            <el-badge v-if="conv.unread_count > 0" :value="conv.unread_count" class="unread-badge" />
          </div>
        </div>
      </div>
    </div>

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
import { ref, onMounted } from 'vue'
import { getConversations } from '@/api/message'
import { ChatDotRound } from '@element-plus/icons-vue'
import ChatDialog from '@/components/ChatDialog.vue'

const loading = ref(false)
const conversations = ref([])
const chatVisible = ref(false)
const chatTarget = ref({
  otherId: null,
  otherName: '',
  otherAvatar: '',
  itemId: null,
})

// 格式化时间
const formatTime = (dateStr) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  const now = new Date()
  const diffMs = now - date
  const diffMins = Math.floor(diffMs / 60000)
  if (diffMins < 1) return '刚刚'
  if (diffMins < 60) return `${diffMins}分钟前`
  const diffHours = Math.floor(diffMins / 60)
  if (diffHours < 24) return `${diffHours}小时前`
  return `${date.getMonth() + 1}/${date.getDate()}`
}

// 加载会话列表
const loadConversations = async () => {
  loading.value = true
  try {
    const res = await getConversations()
    conversations.value = res || []
  } catch (err) {
    console.error('加载会话失败:', err)
  } finally {
    loading.value = false
  }
}

// 打开聊天
const openChat = (conv) => {
  chatTarget.value = {
    otherId: conv.other_id,
    otherName: conv.other_name,
    otherAvatar: conv.other_avatar,
    itemId: conv.item_id,
  }
  chatVisible.value = true
}

onMounted(() => loadConversations())
</script>

<style scoped>
.messages-page {
  max-width: 700px;
  margin: 0 auto;
  padding: 24px 16px;
}

.page-header {
  margin-bottom: 24px;
}
.page-header h2 {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 22px;
  font-weight: 700;
  color: #1E293B;
  margin-bottom: 4px;
}
.page-header p {
  font-size: 14px;
  color: #9CA3AF;
}

.conversation-list {
  display: flex;
  flex-direction: column;
  gap: 2px;
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
}

/* 空状态 */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 64px 24px;
  color: #9CA3AF;
  gap: 8px;
}
.empty-state h3 {
  font-size: 16px;
  color: #6B7280;
}

/* 会话项 */
.conversation-item {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 16px 20px;
  cursor: pointer;
  transition: background 0.15s ease;
  border-bottom: 1px solid #F3F4F6;
}
.conversation-item:last-child {
  border-bottom: none;
}
.conversation-item:hover {
  background: #F9FAFB;
}

.conv-content {
  flex: 1;
  min-width: 0;
}
.conv-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 4px;
}
.conv-name {
  font-size: 15px;
  font-weight: 600;
  color: #1E293B;
}
.conv-time {
  font-size: 12px;
  color: #9CA3AF;
}
.conv-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.conv-last-msg {
  font-size: 13px;
  color: #6B7280;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  max-width: 360px;
}
</style>
