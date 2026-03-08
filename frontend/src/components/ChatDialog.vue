<template>
  <!-- 聊天弹窗组件 -->
  <el-dialog
    v-model="visible"
    :title="dialogTitle"
    width="520px"
    class="chat-dialog"
    :close-on-click-modal="false"
    @close="handleClose"
  >
    <!-- 聊天消息区域 -->
    <div class="chat-messages" ref="messagesContainer">
      <div v-if="loading" class="chat-loading">
        <el-icon class="is-loading"><Loading /></el-icon>
        <span>加载中...</span>
      </div>
      <div v-else-if="messages.length === 0" class="chat-empty">
        <el-icon><ChatDotRound /></el-icon>
        <p>暂无消息，发送第一条消息开始对话吧！</p>
      </div>
      <div
        v-for="msg in messages"
        :key="msg.id"
        class="message-item"
        :class="{ 'is-self': msg.senderId === currentUserId }"
      >
        <el-avatar :size="36" :src="msg.senderId === currentUserId ? currentUserAvatar : otherAvatar">
          {{ msg.senderId === currentUserId ? '我' : otherName?.charAt(0) }}
        </el-avatar>
        <div class="message-bubble">
          <p class="message-text">{{ msg.content }}</p>
          <span class="message-time">{{ formatTime(msg.createdAt) }}</span>
        </div>
      </div>
    </div>

    <!-- 消息输入区域 -->
    <div class="chat-input">
      <el-input
        v-model="inputText"
        type="textarea"
        :rows="2"
        placeholder="输入消息..."
        resize="none"
        @keydown.enter.exact.prevent="send"
      />
      <el-button type="primary" :disabled="!inputText.trim()" @click="send">
        发送
      </el-button>
    </div>
  </el-dialog>
</template>

<script setup>
import { ref, watch, nextTick, computed, onUnmounted } from 'vue'
import { useUserStore } from '@/store/user'
import { sendMessage, getChatHistory } from '@/api/message'
import { ElMessage } from 'element-plus'
import { Loading, ChatDotRound } from '@element-plus/icons-vue'

const props = defineProps({
  // 是否显示
  modelValue: { type: Boolean, default: false },
  // 对方用户ID
  otherUserId: { type: [Number, String], required: true },
  // 对方昵称
  otherName: { type: String, default: '对方' },
  // 对方头像
  otherAvatar: { type: String, default: '' },
  // 关联物品ID（可选）
  itemId: { type: [Number, String], default: null },
  // 关联物品标题（可选，用于弹窗标题）
  itemTitle: { type: String, default: '' },
})

const emit = defineEmits(['update:modelValue'])

const userStore = useUserStore()
const currentUserId = computed(() => userStore.userInfo?.id)
const currentUserAvatar = computed(() => userStore.userInfo?.avatar)

const visible = computed({
  get: () => props.modelValue,
  set: (val) => emit('update:modelValue', val),
})

// 弹窗标题
const dialogTitle = computed(() => {
  let title = `与 ${props.otherName} 的对话`
  if (props.itemTitle) title += ` · ${props.itemTitle}`
  return title
})

const messages = ref([])
const inputText = ref('')
const loading = ref(false)
const messagesContainer = ref(null)
let pollTimer = null

// 格式化消息时间
const formatTime = (dateStr) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  const now = new Date()
  const isToday = date.toDateString() === now.toDateString()
  const hours = String(date.getHours()).padStart(2, '0')
  const mins = String(date.getMinutes()).padStart(2, '0')
  if (isToday) return `${hours}:${mins}`
  return `${date.getMonth() + 1}/${date.getDate()} ${hours}:${mins}`
}

// 滚动到底部
const scrollToBottom = () => {
  nextTick(() => {
    const container = messagesContainer.value
    if (container) container.scrollTop = container.scrollHeight
  })
}

// 加载聊天记录
const loadMessages = async () => {
  try {
    loading.value = messages.value.length === 0
    const res = await getChatHistory(props.otherUserId, props.itemId)
    messages.value = res
    scrollToBottom()
  } catch (err) {
    console.error('加载消息失败:', err)
  } finally {
    loading.value = false
  }
}

// 发送消息
const send = async () => {
  const text = inputText.value.trim()
  if (!text) return

  try {
    await sendMessage({
      receiverId: props.otherUserId,
      itemId: props.itemId,
      content: text,
    })
    inputText.value = ''
    // 立刻刷新消息列表
    await loadMessages()
  } catch (err) {
    ElMessage.error('发送失败：' + (err.message || '未知错误'))
  }
}

// 开启轮询（每 5 秒刷新）
const startPolling = () => {
  stopPolling()
  pollTimer = setInterval(loadMessages, 5000)
}
const stopPolling = () => {
  if (pollTimer) { clearInterval(pollTimer); pollTimer = null }
}

// 监听弹窗打开/关闭
watch(visible, (val) => {
  if (val) {
    loadMessages()
    startPolling()
  } else {
    stopPolling()
  }
})

const handleClose = () => {
  visible.value = false
}

onUnmounted(() => stopPolling())
</script>

<style scoped>
/* 聊天弹窗整体样式 */
.chat-dialog :deep(.el-dialog__body) {
  padding: 0;
  display: flex;
  flex-direction: column;
  height: 480px;
}

/* 消息列表区域 */
.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background: #F9FAFB;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* 空状态与加载中 */
.chat-empty, .chat-loading {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: #9CA3AF;
  gap: 12px;
}
.chat-empty .el-icon, .chat-loading .el-icon {
  font-size: 48px;
}

/* 消息条目 */
.message-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  max-width: 80%;
}

/* 自己发送的消息靠右展示 */
.message-item.is-self {
  flex-direction: row-reverse;
  align-self: flex-end;
}

/* 消息气泡 */
.message-bubble {
  background: white;
  border-radius: 12px;
  padding: 10px 14px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.06);
  max-width: 100%;
}

/* 自己的气泡用蓝色 */
.message-item.is-self .message-bubble {
  background: linear-gradient(135deg, #3B82F6, #2563EB);
  color: white;
}

.message-text {
  font-size: 14px;
  line-height: 1.6;
  word-break: break-word;
  margin: 0;
}

.message-time {
  display: block;
  font-size: 11px;
  color: #9CA3AF;
  margin-top: 4px;
  text-align: right;
}
.message-item.is-self .message-time {
  color: rgba(255, 255, 255, 0.7);
}

/* 输入区域 */
.chat-input {
  display: flex;
  gap: 10px;
  padding: 12px 20px;
  border-top: 1px solid #E5E7EB;
  background: white;
  align-items: flex-end;
}
.chat-input .el-textarea {
  flex: 1;
}
.chat-input .el-button {
  height: 54px;
  padding: 0 24px;
  border-radius: 10px;
}
</style>
