<template>
  <div class="records-page">
    <!-- 页面标题 -->
    <div class="page-title-bar">
      <h2>找回记录</h2>
      <span class="subtitle">共 {{ total }} 条找回记录</span>
    </div>

    <!-- 搜索栏 -->
    <div class="search-bar">
      <el-input
        v-model="searchForm.keyword"
        placeholder="搜索物品标题..."
        clearable
        style="width: 280px"
        @keyup.enter="handleSearch"
      >
        <template #prefix>
          <el-icon><Search /></el-icon>
        </template>
      </el-input>
      <el-select v-model="searchForm.category" placeholder="物品分类" clearable style="width: 140px">
        <el-option label="电子设备" value="电子设备" />
        <el-option label="证件卡片" value="证件卡片" />
        <el-option label="生活用品" value="生活用品" />
        <el-option label="书籍资料" value="书籍资料" />
        <el-option label="钥匙" value="钥匙" />
        <el-option label="其他" value="其他" />
      </el-select>
      <el-button type="primary" @click="handleSearch">搜索</el-button>
    </div>

    <!-- 找回记录卡片列表 -->
    <div v-loading="loading" class="records-grid">
      <div v-for="item in recordList" :key="item.id" class="record-card">
        <!-- 物品图片 -->
        <div class="card-image">
          <img
            v-if="item.images && item.images.length > 0"
            :src="item.images[0]"
            alt="物品图片"
            @error="(e) => e.target.src = 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22%3E%3Crect fill=%22%23f1f5f9%22 width=%22100%22 height=%22100%22/%3E%3Ctext x=%2250%22 y=%2255%22 text-anchor=%22middle%22 fill=%22%2394a3b8%22 font-size=%2214%22%3E无图片%3C/text%3E%3C/svg%3E'"
          />
          <div v-else class="no-image">
            <el-icon :size="32"><Picture /></el-icon>
            <span>无图片</span>
          </div>
          <el-tag class="type-badge" :type="item.type === 'lost' ? 'danger' : 'success'" size="small">
            {{ item.type === 'lost' ? '寻物' : '招领' }}
          </el-tag>
          <el-tag class="status-badge" type="success" size="small" effect="dark">
            ✓ 已找回
          </el-tag>
        </div>

        <!-- 物品信息 -->
        <div class="card-body">
          <h3 class="card-title">{{ item.title }}</h3>
          <div class="card-meta">
            <span class="meta-item">
              <el-icon><Location /></el-icon>
              {{ item.location || '未知地点' }}
            </span>
            <span class="meta-item">
              <el-icon><Folder /></el-icon>
              {{ item.category || '未分类' }}
            </span>
          </div>
          <p class="card-desc">{{ item.description || '无详细描述' }}</p>

          <!-- 失主/发布者信息 -->
          <div class="author-info">
            <el-avatar :size="28" :src="item.authorAvatar" />
            <div class="author-detail">
              <span class="author-name">{{ item.authorName || '匿名用户' }}</span>
              <span class="author-contact" v-if="item.contact">
                <el-icon><Phone /></el-icon>
                {{ item.contact }}
              </span>
            </div>
          </div>

          <!-- 时间信息 -->
          <div class="card-time">
            <span>发布：{{ formatDate(item.createdAt) }}</span>
            <span>找回：{{ formatDate(item.updatedAt) }}</span>
          </div>
        </div>

        <!-- 操作按钮 -->
        <div class="card-actions">
          <el-button type="primary" size="small" text @click="viewDetail(item)">
            查看详情
          </el-button>
        </div>
      </div>

      <!-- 空状态 -->
      <div v-if="!loading && recordList.length === 0" class="empty-state">
        <el-icon :size="48"><CircleCheck /></el-icon>
        <p>暂无找回记录</p>
      </div>
    </div>

    <!-- 分页 -->
    <div class="pagination-wrapper" v-if="total > 0">
      <el-pagination
        v-model:current-page="searchForm.page"
        v-model:page-size="searchForm.pageSize"
        :total="total"
        :page-sizes="[12, 24, 48]"
        layout="total, sizes, prev, pager, next"
        @size-change="fetchRecords"
        @current-change="fetchRecords"
        background
      />
    </div>

    <!-- 详情弹窗 -->
    <el-dialog v-model="detailVisible" title="找回记录详情" width="680px" top="5vh">
      <div v-if="currentItem" class="detail-content">
        <!-- 图片展示 -->
        <div class="detail-images" v-if="currentItem.images && currentItem.images.length > 0">
          <el-image
            v-for="(img, idx) in currentItem.images"
            :key="idx"
            :src="img"
            :preview-src-list="currentItem.images"
            fit="cover"
            class="detail-img"
          />
        </div>

        <!-- 信息表格 -->
        <el-descriptions :column="2" border>
          <el-descriptions-item label="物品标题" :span="2">{{ currentItem.title }}</el-descriptions-item>
          <el-descriptions-item label="类型">
            <el-tag :type="currentItem.type === 'lost' ? 'danger' : 'success'" size="small">
              {{ currentItem.type === 'lost' ? '寻物' : '招领' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="分类">{{ currentItem.category || '-' }}</el-descriptions-item>
          <el-descriptions-item label="地点">{{ currentItem.location || '-' }}</el-descriptions-item>
          <el-descriptions-item label="联系方式">{{ currentItem.contact || '-' }}</el-descriptions-item>
          <el-descriptions-item label="发布者">{{ currentItem.authorName || '-' }}</el-descriptions-item>
          <el-descriptions-item label="浏览量">{{ currentItem.viewCount || 0 }}</el-descriptions-item>
          <el-descriptions-item label="发布时间">{{ currentItem.createdAt }}</el-descriptions-item>
          <el-descriptions-item label="找回时间">{{ currentItem.updatedAt }}</el-descriptions-item>
          <el-descriptions-item label="详细描述" :span="2">
            {{ currentItem.description || '无' }}
          </el-descriptions-item>
        </el-descriptions>
      </div>
      <template #footer>
        <el-button @click="detailVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Search, Location, Folder, Phone, Picture, CircleCheck } from '@element-plus/icons-vue'
import { getRecords } from '@/api/admin'

const loading = ref(false)
const recordList = ref([])
const total = ref(0)
const detailVisible = ref(false)
const currentItem = ref(null)

const searchForm = reactive({
  keyword: '',
  category: '',
  page: 1,
  pageSize: 12,
})

// 格式化日期
const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return dateStr.replace('T', ' ').substring(0, 16)
}

// 获取找回记录
const fetchRecords = async () => {
  loading.value = true
  try {
    const res = await getRecords(searchForm)
    recordList.value = res.records
    total.value = res.total
  } finally {
    loading.value = false
  }
}

// 搜索
const handleSearch = () => {
  searchForm.page = 1
  fetchRecords()
}

// 查看详情
const viewDetail = (item) => {
  currentItem.value = item
  detailVisible.value = true
}

onMounted(() => {
  fetchRecords()
})
</script>

<style scoped>
.records-page {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 20px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.04);
}

.page-title-bar {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 24px;
}

.page-title-bar h2 {
  font-size: 20px;
  font-weight: 700;
  color: #1E293B;
  margin: 0;
}

.subtitle {
  font-size: 13px;
  color: #94A3B8;
}

.search-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

/* 卡片网格 */
.records-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
  min-height: 200px;
}

.record-card {
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 16px;
  overflow: hidden;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  background: rgba(255, 255, 255, 0.6);
}

.record-card:hover {
  box-shadow: 0 14px 40px rgba(0, 0, 0, 0.08);
  transform: translateY(-4px);
  background: rgba(255, 255, 255, 0.9);
}

/* 卡片图片区域 */
.card-image {
  position: relative;
  height: 180px;
  background: rgba(248, 250, 252, 0.5);
  overflow: hidden;
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.no-image {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: #94A3B8;
}

.type-badge {
  position: absolute;
  top: 10px;
  left: 10px;
}

.status-badge {
  position: absolute;
  top: 10px;
  right: 10px;
}

/* 卡片内容 */
.card-body {
  padding: 16px;
}

.card-title {
  font-size: 16px;
  font-weight: 600;
  color: #1E293B;
  margin: 0 0 8px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.card-meta {
  display: flex;
  gap: 16px;
  margin-bottom: 8px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: #64748B;
}

.card-desc {
  font-size: 13px;
  color: #64748B;
  line-height: 1.6;
  margin: 0 0 12px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* 发布者信息 */
.author-info {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px;
  background: rgba(248, 250, 252, 0.6);
  border-radius: 8px;
  margin-bottom: 8px;
}

.author-detail {
  display: flex;
  flex-direction: column;
}

.author-name {
  font-size: 13px;
  font-weight: 600;
  color: #1E293B;
}

.author-contact {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 12px;
  color: #64748B;
}

.card-time {
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  color: #94A3B8;
}

/* 操作区 */
.card-actions {
  padding: 0 16px 12px;
  display: flex;
  justify-content: flex-end;
}

/* 空状态 */
.empty-state {
  grid-column: 1 / -1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 0;
  color: #94A3B8;
}

.empty-state p {
  margin-top: 12px;
  font-size: 14px;
}

/* 分页 */
.pagination-wrapper {
  display: flex;
  justify-content: flex-end;
  margin-top: 24px;
}

/* 详情弹窗 */
.detail-images {
  display: flex;
  gap: 8px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.detail-img {
  width: 120px;
  height: 120px;
  border-radius: 8px;
  cursor: pointer;
}

@media (max-width: 768px) {
  .records-grid {
    grid-template-columns: 1fr;
  }
}
</style>
