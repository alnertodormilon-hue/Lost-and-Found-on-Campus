<template>
  <div class="my-posts-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-title">
          <h1>我的发布</h1>
          <p>管理您发布的寻物和招领信息</p>
        </div>
        <el-radio-group v-model="filterType" size="small" @change="handleFilter">
          <el-radio-button value="all">全部</el-radio-button>
          <el-radio-button value="lost">寻物</el-radio-button>
          <el-radio-button value="found">招领</el-radio-button>
        </el-radio-group>
      </div>
    </div>

    <el-empty v-if="!postList.length && !loading" description="暂无发布记录">
      <el-button type="primary" @click="$router.push('/post/lost')">
        <el-icon><Plus /></el-icon>发布第一条信息
      </el-button>
    </el-empty>

    <div v-else class="posts-grid">
      <div
        v-for="item in postList"
        :key="item.id"
        class="post-card"
        :class="[item.type, item.status]"
      >
        <div class="card-image" v-if="item.images?.length">
          <el-image :src="item.images[0]" fit="cover" lazy />
          <div class="image-count" v-if="item.images.length > 1">
            +{{ item.images.length - 1 }}
          </div>
        </div>
        <div class="card-no-image" v-else>
          <el-icon><Picture /></el-icon>
        </div>

        <div class="card-content">
          <div class="card-header">
            <div class="card-tags">
              <span class="type-tag" :class="item.type">
                {{ item.type === 'lost' ? '寻物' : '招领' }}
              </span>
              <span class="category-tag">{{ item.category }}</span>
            </div>
            <span class="status-badge" :class="item.status">
              {{ item.status === 'resolved' ? '已解决' : '进行中' }}
            </span>
          </div>

          <h4 class="card-title">{{ item.title }}</h4>
          <p class="card-desc">{{ item.description }}</p>

          <div class="card-footer">
            <span class="card-time">{{ formatDate(item.createdAt) }}</span>
            <div class="card-actions">
              <el-button type="primary" link @click="goDetail(item.id)">查看</el-button>
              <el-button type="danger" link @click="handleDelete(item)">删除</el-button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="pagination-wrapper" v-if="total > 0">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :total="total"
        :page-sizes="[8, 16, 24]"
        layout="prev, pager, next"
        @current-change="fetchPosts"
        background
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, Picture } from '@element-plus/icons-vue'
import { getMyPosts, deletePost } from '@/api/user'
import { formatDate } from '@/utils/common'

const router = useRouter()
const loading = ref(false)
const postList = ref([])
const filterType = ref('all')
const page = ref(1)
const pageSize = ref(8)
const total = ref(0)

const fetchPosts = async () => {
  loading.value = true
  try {
    const params = {
      page: page.value,
      pageSize: pageSize.value,
      type: filterType.value === 'all' ? undefined : filterType.value,
    }
    const res = await getMyPosts(params)
    postList.value = res.records
    total.value = res.total
  } finally {
    loading.value = false
  }
}

const handleFilter = () => {
  page.value = 1
  fetchPosts()
}

const goDetail = (id) => {
  router.push(`/detail/${id}`)
}

const handleDelete = (item) => {
  ElMessageBox.confirm(
    `确定要删除"${item.title}"吗？`,
    '确认删除',
    {
      confirmButtonText: '确定删除',
      cancelButtonText: '取消',
      type: 'warning',
    }
  ).then(async () => {
    await deletePost(item.id)
    ElMessage.success('删除成功')
    fetchPosts()
  })
}

onMounted(() => {
  fetchPosts()
})
</script>

<style scoped>
.my-posts-page {
  max-width: 1000px;
  margin: 0 auto;
}

.page-header {
  background: white;
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 20px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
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

.posts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.post-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  cursor: pointer;
}

.post-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px -8px rgba(0, 0, 0, 0.12);
}

.post-card.lost {
  border-top: 3px solid #EF4444;
}

.post-card.found {
  border-top: 3px solid #10B981;
}

.card-image {
  position: relative;
  height: 160px;
  overflow: hidden;
}

.card-image :deep(.el-image) {
  width: 100%;
  height: 100%;
}

.image-count {
  position: absolute;
  bottom: 8px;
  right: 8px;
  padding: 4px 10px;
  background: rgba(0, 0, 0, 0.6);
  color: white;
  border-radius: 20px;
  font-size: 12px;
}

.card-no-image {
  height: 160px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #F3F4F6 0%, #E5E7EB 100%);
  color: #9CA3AF;
  font-size: 40px;
}

.card-content {
  padding: 16px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.card-tags {
  display: flex;
  gap: 8px;
}

.type-tag {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 600;
}

.type-tag.lost {
  background: #FEE2E2;
  color: #DC2626;
}

.type-tag.found {
  background: #D1FAE5;
  color: #059669;
}

.category-tag {
  padding: 2px 8px;
  background: #F3F4F6;
  border-radius: 4px;
  font-size: 11px;
  color: #6B7280;
}

.status-badge {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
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

.card-title {
  font-size: 15px;
  font-weight: 600;
  color: #1E293B;
  margin-bottom: 8px;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-desc {
  font-size: 13px;
  color: #6B7280;
  line-height: 1.5;
  margin-bottom: 12px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid #F3F4F6;
}

.card-time {
  font-size: 12px;
  color: #9CA3AF;
}

.card-actions {
  display: flex;
  gap: 8px;
}

.pagination-wrapper {
  display: flex;
  justify-content: center;
  margin-top: 32px;
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }
  
  .posts-grid {
    grid-template-columns: 1fr;
  }
}
</style>
