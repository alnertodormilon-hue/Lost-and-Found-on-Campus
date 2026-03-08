<template>
  <div class="detail-page">
    <div class="page-container">
      <!-- 左侧内容 -->
      <div class="main-content">
        <!-- 头部信息 -->
        <div class="detail-header" :class="post.type">
          <div class="header-tags">
            <span class="type-tag">{{ post.type === 'lost' ? '寻物' : '招领' }}</span>
            <el-tag size="small" effect="plain">{{ post.category }}</el-tag>
          </div>
          <span class="status-badge" :class="post.status">
            {{ post.status === 'resolved' ? '已解决' : '进行中' }}
          </span>
        </div>

        <!-- 图片展示 -->
        <div class="image-gallery" v-if="post.images?.length">
          <div class="main-image">
            <el-image :src="currentImage" fit="cover" :preview-src-list="post.images" />
          </div>
          <div class="thumbnail-list" v-if="post.images.length > 1">
            <div
              v-for="(img, index) in post.images"
              :key="index"
              class="thumbnail"
              :class="{ active: currentImage === img }"
              @click="currentImage = img"
            >
              <el-image :src="img" fit="cover" />
            </div>
          </div>
        </div>

        <!-- 标题和描述 -->
        <div class="detail-body">
          <h1 class="detail-title">{{ post.title }}</h1>
          
          <div class="meta-info">
            <div class="meta-item">
              <el-icon><Location /></el-icon>
              <span>{{ post.location }}</span>
            </div>
            <div class="meta-item">
              <el-icon><Clock /></el-icon>
              <span>{{ formatDate(post.createdAt) }}</span>
            </div>
          </div>

          <div class="detail-description">
            <h3>详细描述</h3>
            <p>{{ post.description }}</p>
          </div>

          <div class="action-buttons">
            <el-button type="primary" size="large" @click="openChat">
              <el-icon><ChatDotRound /></el-icon>
              联系{{ post.type === 'lost' ? '失主' : '拾主' }}
            </el-button>
            <el-button size="large" @click="sharePost">
              <el-icon><Share /></el-icon>
              分享
            </el-button>
          </div>

          <!-- 聊天弹窗 -->
          <ChatDialog
            v-model="chatVisible"
            :other-user-id="post.authorId"
            :other-name="post.author?.nickname || '对方'"
            :other-avatar="post.author?.avatar || ''"
            :item-id="post.id"
            :item-title="post.title"
          />
        </div>
      </div>

      <!-- 右侧侧边栏 -->
      <div class="sidebar">
        <!-- 发布者信息 -->
        <div class="info-card">
          <div class="author-info">
            <el-avatar :size="64" :src="post.author?.avatar" />
            <h4>{{ post.author?.nickname }}</h4>
            <p>发布于 {{ getRelativeTime(post.createdAt) }}</p>
          </div>
        </div>

        <!-- 智能推荐 -->
        <div class="info-card" v-if="recommendList.length">
          <h4 class="card-title">
            <el-icon><MagicStick /></el-icon>
            可能匹配
          </h4>
          <div class="recommend-list">
            <div
              v-for="item in recommendList"
              :key="item.id"
              class="recommend-item"
              @click="goDetail(item.id)"
            >
              <div class="recommend-header">
                <span class="recommend-type" :class="item.type">
                  {{ item.type === 'lost' ? '寻物' : '招领' }}
                </span>
                <span class="match-score">匹配度 {{ item.matchScore }}%</span>
              </div>
              <h5>{{ item.title }}</h5>
              <p>{{ item.location }} · {{ item.category }}</p>
            </div>
          </div>
        </div>

        <!-- 安全提示 -->
        <div class="info-card tips-card">
          <h4 class="card-title">
            <el-icon><Warning /></el-icon>
            安全提示
          </h4>
          <ul class="tips-list">
            <li>请在公共场所进行交易</li>
            <li>核实物品信息后再交接</li>
            <li>切勿轻信转账要求</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'
import { Location, Clock, ChatDotRound, Share, MagicStick, Warning } from '@element-plus/icons-vue'
import { getPostDetail, getRecommendations } from '@/api/post'
import { formatDate, getRelativeTime } from '@/utils/common'
import ChatDialog from '@/components/ChatDialog.vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const post = ref({})
const recommendList = ref([])
const chatVisible = ref(false)
const currentImage = ref('')

const fetchDetail = async () => {
  loading.value = true
  try {
    const id = route.params.id
    const res = await getPostDetail(id)
    post.value = res
    currentImage.value = res.images?.[0] || ''
    fetchRecommendations(id)
  } finally {
    loading.value = false
  }
}

const fetchRecommendations = async (id) => {
  try {
    const res = await getRecommendations(id)
    recommendList.value = res.slice(0, 3)
  } catch (error) {
    console.error(error)
  }
}

const goDetail = (id) => {
  router.push(`/detail/${id}`).then(() => {
    fetchDetail()
  })
}

// 打开与发布者的聊天弹窗
const openChat = () => {
  if (!userStore.isLogin) {
    ElMessage.warning('请先登录后再联系对方')
    router.push('/login')
    return
  }
  // 不能给自己发消息
  if (String(userStore.userInfo?.id) === String(post.value.authorId)) {
    ElMessage.info('这是您自己发布的信息哦')
    return
  }
  chatVisible.value = true
}

const sharePost = () => {
  if (navigator.share) {
    navigator.share({
      title: post.value.title,
      text: post.value.description,
      url: window.location.href,
    })
  } else {
    navigator.clipboard.writeText(window.location.href)
    ElMessage.success('链接已复制')
  }
}

onMounted(() => {
  fetchDetail()
})
</script>

<style scoped>
.detail-page {
  max-width: 1000px;
  margin: 0 auto;
}

.page-container {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 24px;
}

.main-content {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

/* 头部 */
.detail-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 24px;
  background: #F9FAFB;
}

.detail-header.lost {
  border-left: 4px solid #EF4444;
}

.detail-header.found {
  border-left: 4px solid #10B981;
}

.header-tags {
  display: flex;
  gap: 8px;
  align-items: center;
}

.type-tag {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  color: white;
}

.detail-header.lost .type-tag {
  background: #EF4444;
}

.detail-header.found .type-tag {
  background: #10B981;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.status-badge.pending {
  background: #FEF3C7;
  color: #D97706;
}

.status-badge.resolved {
  background: #D1FAE5;
  color: #059669;
}

/* 图片画廊 */
.image-gallery {
  padding: 24px;
  border-bottom: 1px solid #E5E7EB;
}

.main-image {
  height: 360px;
  border-radius: 12px;
  overflow: hidden;
  margin-bottom: 12px;
}

.main-image :deep(.el-image) {
  width: 100%;
  height: 100%;
}

.thumbnail-list {
  display: flex;
  gap: 8px;
}

.thumbnail {
  width: 80px;
  height: 80px;
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  border: 2px solid transparent;
  transition: all 0.2s ease;
}

.thumbnail:hover {
  opacity: 0.8;
}

.thumbnail.active {
  border-color: #2563EB;
}

.thumbnail :deep(.el-image) {
  width: 100%;
  height: 100%;
}

/* 内容体 */
.detail-body {
  padding: 24px;
}

.detail-title {
  font-size: 24px;
  font-weight: 700;
  color: #1E293B;
  margin-bottom: 16px;
}

.meta-info {
  display: flex;
  gap: 24px;
  margin-bottom: 24px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  color: #6B7280;
}

.detail-description {
  margin-bottom: 24px;
}

.detail-description h3 {
  font-size: 16px;
  font-weight: 600;
  color: #374151;
  margin-bottom: 12px;
}

.detail-description p {
  font-size: 15px;
  line-height: 1.7;
  color: #4B5563;
  white-space: pre-wrap;
}

.contact-section {
  margin-bottom: 24px;
}

.contact-section h3 {
  font-size: 16px;
  font-weight: 600;
  color: #374151;
  margin-bottom: 12px;
}

.contact-card {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  background: #F3F4F6;
  border-radius: 10px;
  font-size: 15px;
  color: #374151;
}

.action-buttons {
  display: flex;
  gap: 12px;
  padding-top: 24px;
  border-top: 1px solid #E5E7EB;
}

.action-buttons .el-button {
  flex: 1;
  padding: 14px 24px;
  font-size: 15px;
}

.action-buttons .el-button--primary {
  background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
  border: none;
}

/* 侧边栏 */
.sidebar {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.info-card {
  background: white;
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.author-info {
  text-align: center;
}

.author-info .el-avatar {
  margin-bottom: 12px;
}

.author-info h4 {
  font-size: 16px;
  font-weight: 600;
  color: #1E293B;
  margin-bottom: 4px;
}

.author-info p {
  font-size: 13px;
  color: #9CA3AF;
}

.card-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 15px;
  font-weight: 600;
  color: #374151;
  margin-bottom: 16px;
}

.recommend-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.recommend-item {
  padding: 16px;
  background: #F9FAFB;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.recommend-item:hover {
  background: #F3F4F6;
}

.recommend-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.recommend-type {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 600;
}

.recommend-type.lost {
  background: #FEE2E2;
  color: #DC2626;
}

.recommend-type.found {
  background: #D1FAE5;
  color: #059669;
}

.match-score {
  font-size: 12px;
  color: #2563EB;
  font-weight: 500;
}

.recommend-item h5 {
  font-size: 14px;
  font-weight: 600;
  color: #1E293B;
  margin-bottom: 4px;
  line-height: 1.4;
}

.recommend-item p {
  font-size: 12px;
  color: #6B7280;
}

.tips-card {
  background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
}

.tips-card .card-title {
  color: #92400E;
}

.tips-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.tips-list li {
  padding: 8px 0;
  font-size: 13px;
  color: #78350F;
  border-bottom: 1px solid rgba(146, 64, 14, 0.1);
}

.tips-list li:last-child {
  border-bottom: none;
}

@media (max-width: 768px) {
  .page-container {
    grid-template-columns: 1fr;
  }
  
  .main-image {
    height: 240px;
  }
  
  .meta-info {
    flex-wrap: wrap;
    gap: 12px;
  }
}
</style>
