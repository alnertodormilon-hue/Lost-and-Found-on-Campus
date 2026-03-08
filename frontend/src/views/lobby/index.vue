<template>
  <div class="explore-page">
    <!-- 顶部标题和搜索 (采用与首页一样的 Hero UI) -->
    <div class="hero-wrapper">
      <section class="hero-section">
        <!-- 装饰背景图形 (动态扩散发光球体) -->
        <div class="hero-bg-shapes">
          <div class="shape shape-1"></div>
          <div class="shape shape-2"></div>
          <div class="shape shape-3"></div>
          <div class="shape shape-4"></div>
        </div>
        
        <!-- 悬浮玻璃态几何装饰物 -->
        <div class="hero-decor left-decor">
          <div class="glass-element glass-circle"></div>
          <div class="glass-element glass-capsule"></div>
        </div>
        <div class="hero-decor right-decor">
          <div class="glass-element glass-card">
            <div class="mini-line"></div>
            <div class="mini-line short"></div>
          </div>
          <div class="glass-element glass-ring"></div>
        </div>
        
        <div class="hero-content">
          <h1 class="hero-title">物品大厅</h1>
          <p class="hero-subtitle">浏览全网寻找、招领的各类物品</p>
          
          <!-- 搜索框与数据概览 (磨砂玻璃面板) -->
          <div class="search-glass-panel">
            <div class="search-box">
              <div class="search-input-flex">
                <el-input
                  v-model="searchForm.keyword"
                  placeholder="搜索物品名称、特征或地点..."
                  size="large"
                  clearable
                  class="custom-search-input"
                  @keyup.enter="handleSearch"
                  @clear="handleSearch"
                />
                <el-button type="primary" class="search-btn" @click="handleSearch">
                  <el-icon><Search /></el-icon>
                </el-button>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>

    <div class="explore-container">
      <!-- 过滤区 -->
      <div class="filter-section">
        <!-- 物品类型过滤 (寻物/招领) -->
        <div class="filter-row">
          <span class="filter-label">类型：</span>
          <div class="filter-options">
            <span 
              class="filter-option"
              :class="{ active: searchForm.type === '' || searchForm.type === 'all' }"
              @click="handleFilter('type', 'all')"
            >全部</span>
            <span 
              class="filter-option"
              :class="{ active: searchForm.type === 'lost' }"
              @click="handleFilter('type', 'lost')"
            >寻物启事</span>
            <span 
              class="filter-option"
              :class="{ active: searchForm.type === 'found' }"
              @click="handleFilter('type', 'found')"
            >失物招领</span>
          </div>
        </div>

        <!-- 物品类别过滤 -->
        <div class="filter-row">
          <span class="filter-label">分类：</span>
          <div class="filter-options">
            <span 
              class="filter-option"
              :class="{ active: !searchForm.category }"
              @click="handleFilter('category', '')"
            >全部</span>
            <span 
              v-for="cat in categories" 
              :key="cat"
              class="filter-option"
              :class="{ active: searchForm.category === cat }"
              @click="handleFilter('category', cat)"
            >{{ cat }}</span>
          </div>
        </div>
        
        <!-- 物品状态过滤 -->
        <div class="filter-row">
          <span class="filter-label">状态：</span>
          <div class="filter-options">
            <span 
              class="filter-option"
              :class="{ active: searchForm.status === '' || searchForm.status === 'all' }"
              @click="handleFilter('status', 'all')"
            >全部</span>
            <span 
              class="filter-option"
              :class="{ active: searchForm.status === 'pending' }"
              @click="handleFilter('status', 'pending')"
            >寻找中 / 待认领</span>
            <span 
              class="filter-option"
              :class="{ active: searchForm.status === 'resolved' }"
              @click="handleFilter('status', 'resolved')"
            >已完成</span>
          </div>
        </div>
      </div>

      <!-- 内容展示区 -->
      <div class="content-section">
        <div class="list-header">
          <span class="result-count">共找到 <strong>{{ total }}</strong> 个相关物品</span>
        </div>

        <!-- 物品网格列表 -->
        <div v-if="loading" class="loading-state">
          <el-skeleton :rows="5" animated />
        </div>
        
        <div v-else-if="postList.length === 0" class="empty-state">
          <el-empty description="暂未找到符合条件的物品" />
        </div>

        <div v-else class="post-grid">
          <div 
            v-for="item in postList" 
            :key="item.id" 
            class="item-card-modern"
            @click="goToDetail(item.id)"
          >
            <div class="card-img-box">
              <el-image v-if="item.images?.length" :src="item.images[0]" fit="cover" lazy />
              <div v-else class="image-placeholder-modern">
                <el-icon><PictureFilled /></el-icon>
              </div>
              <!-- 状态与类型标签悬浮 -->
              <div class="card-tags">
                <span class="type-tag" :class="item.type">
                  {{ item.type === 'lost' ? '寻物' : '招领' }}
                </span>
                <span class="status-tag" :class="item.status === 'resolved' ? 'resolved' : 'pending'">
                  {{ item.status === 'resolved' ? '已解决' : '寻找中' }}
                </span>
              </div>
              <!-- Hover时的快捷操作层 -->
              <div class="card-hover-overlay">
                <!-- 取消 mockShare 可直接使用原生功能或预留 API -->
                <el-button circle @click.stop="goToDetail(item.id)"><el-icon><View /></el-icon></el-button>
              </div>
            </div>
            
            <div class="card-info">
              <div class="info-top">
                <span class="category-text">{{ item.category }}</span>
                <span class="time-text">{{ getRelativeTime(item.createdAt) }}</span>
              </div>
              <h3 class="item-title" :title="item.title">{{ item.title }}</h3>
              <div class="item-location">
                <el-icon><Location /></el-icon>
                <span class="location-text">{{ item.location || '未知地点' }}</span>
              </div>
              
              <div class="card-divider"></div>
              
              <!-- 底部用户信息 -->
              <div class="card-user">
                <div class="user-avatar-wrap">
                  <el-avatar :size="28" :src="item.authorAvatar" icon="UserFilled" />
                  <span class="user-name">{{ item.authorName || '匿名同学' }}</span>
                </div>
                <el-button plain size="small" round class="contact-btn">联系Ta</el-button>
              </div>
            </div>
          </div>
        </div>

        <!-- 分页组件 -->
        <div v-if="total > 0" class="pagination-container">
          <el-pagination
            v-model:current-page="searchForm.page"
            v-model:page-size="searchForm.pageSize"
            layout="prev, pager, next"
            :total="total"
            background
            @current-change="handleSearch"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { Search, Picture, Location, View, PictureFilled, Share, UserFilled } from '@element-plus/icons-vue'
import { getPosts } from '@/api/post'
import { getRelativeTime } from '@/utils/common'

const route = useRoute()
const router = useRouter()

// 定义可用分类
const categories = [
  '校园卡/证件',
  '数码产品',
  '钱包/现金',
  '书籍/文具',
  '日用品/伞',
  '衣服/饰品',
  '运动器材',
  '其他'
]

// 筛选表单
const searchForm = reactive({
  keyword: '',
  category: '',
  type: 'all', // all, lost, found
  status: 'all', // all, pending, resolved
  page: 1,
  pageSize: 12
})

const loading = ref(false)
const postList = ref([])
const total = ref(0)

// 过滤项点击事件
const handleFilter = (key, value) => {
  if (searchForm[key] !== value) {
    searchForm[key] = value
    searchForm.page = 1 // 重置页码
    updateUrl()
  }
}

// 触发搜索
const handleSearch = () => {
  searchForm.page = 1
  updateUrl()
}

// 将表单状态同步至URL Query
const updateUrl = () => {
  const query = {}
  if (searchForm.keyword) query.keyword = searchForm.keyword
  if (searchForm.category) query.category = searchForm.category
  if (searchForm.type !== 'all') query.type = searchForm.type
  if (searchForm.status !== 'all') query.status = searchForm.status
  
  router.replace({ path: '/lobby', query })
  fetchPosts()
}

// 获取帖子列表
const fetchPosts = async () => {
  loading.value = true
  try {
    const params = { ...searchForm }
    // 剔除无意义条件
    if (params.type === 'all') delete params.type
    if (params.status === 'all') delete params.status
    if (!params.category) delete params.category
    
    const res = await getPosts(params)
    postList.value = res.records || []
    total.value = res.total || 0
  } catch (error) {
    console.error('获取列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 响应URL中的搜索参数变化
watch(() => route.query, (newQuery) => {
  if (route.name === 'Lobby') {
    Object.assign(searchForm, {
      ...searchForm, // 保留默认值
      keyword: newQuery.keyword || '',
      category: newQuery.category || '',
      type: newQuery.type || 'all',
      status: newQuery.status || 'all',
      page: 1
    })
    fetchPosts()
  }
}, { immediate: true })

// 跳转到详情
const goToDetail = (id) => {
  router.push(`/detail/${id}`)
}
</script>

<style scoped>
.explore-page {
  min-height: calc(100vh - 64px - 70px);
  background: #F8FAFC;
  padding-bottom: 40px;
}

/* ================= 头部 Hero 区域 (Overlap Layout 同步首页) ================= */
.hero-wrapper {
  position: relative;
  /* 大厅页面不需要底下悬浮卡片的80px margin位移，因此取消 */
}

.hero-section {
  position: relative;
  background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 50%, #3B82F6 100%);
  padding: 80px 20px 80px; 
  text-align: center;
  color: white;
  overflow: hidden;
  border-radius: 36px;
  margin: 16px 16px 32px 16px;
  box-shadow: 0 10px 40px rgba(37, 99, 235, 0.15);
}

.hero-bg-shapes { position: absolute; inset: 0; pointer-events: none; opacity: 0.8; }
.shape { position: absolute; border-radius: 50%; filter: blur(80px); animation: float-blob 12s infinite alternate cubic-bezier(0.45, 0, 0.55, 1); }

@keyframes float-blob { 
  0% { transform: translate(0, 0) scale(1); } 
  50% { transform: translate(40px, -40px) scale(1.1); } 
  100% { transform: translate(-40px, 40px) scale(0.9); } 
}

.shape-1 { width: 500px; height: 500px; background: rgba(147, 197, 253, 0.3); top: -100px; left: -100px; }
.shape-2 { width: 400px; height: 400px; background: rgba(96, 165, 250, 0.4); bottom: -50px; right: -50px; animation-delay: -4s; }
.shape-3 { width: 300px; height: 300px; background: rgba(59, 130, 246, 0.4); top: 20%; right: 20%; animation-delay: -8s; }
.shape-4 { width: 350px; height: 350px; background: rgba(29, 78, 216, 0.3); bottom: 10%; left: 30%; animation-delay: -2s; }

.hero-decor { position: absolute; top: 0; bottom: 0; width: 350px; pointer-events: none; z-index: 5; }
@media screen and (max-width: 768px) {
  .hero-decor { display: none; }
}
.left-decor { left: 0; }
.right-decor { right: 0; }
.glass-element { position: absolute; background: linear-gradient(135deg, rgba(255, 255, 255, 0.2), rgba(255, 255, 255, 0.02)); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.3); box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15); animation: float-obj 8s infinite ease-in-out alternate; }

@keyframes float-obj { 0% { transform: translateY(0) rotate(var(--rot, 0deg)); } 100% { transform: translateY(-30px) rotate(var(--rot, 0deg)); } }

.glass-circle { width: 120px; height: 120px; border-radius: 50%; top: 15%; left: 20%; animation-delay: -2s; }
.glass-capsule { width: 160px; height: 56px; border-radius: 28px; bottom: 35%; left: 45%; --rot: -15deg; animation-duration: 10s; }
.glass-card { width: 140px; height: 160px; border-radius: 24px; top: 10%; right: 25%; padding: 24px; display: flex; flex-direction: column; gap: 16px; --rot: 12deg; animation-delay: -1s; }
.mini-line { height: 12px; background: rgba(255, 255, 255, 0.4); border-radius: 6px; width: 100%; }
.mini-line.short { width: 50%; }
.glass-ring { width: 130px; height: 130px; border-radius: 50%; border: 12px solid rgba(255, 255, 255, 0.2); background: transparent; backdrop-filter: none; box-shadow: none; bottom: 30%; right: 40%; --rot: 8deg; animation-duration: 9s; }

.hero-content { position: relative; z-index: 10; max-width: 800px; margin: 0 auto; }
.hero-title { font-size: 44px; font-weight: 800; letter-spacing: -1px; margin-bottom: 16px; text-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.hero-subtitle { font-size: 18px; color: rgba(255, 255, 255, 0.9); margin-bottom: 40px; font-weight: 300; }

.search-glass-panel { background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255, 255, 255, 0.2); border-radius: 24px; padding: 32px; box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1); }
.search-box { margin-bottom: 0; } 
.search-input-flex { display: flex; align-items: center; gap: 12px; }
.custom-search-input { flex: 1; }
.custom-search-input :deep(.el-input__wrapper) { border-radius: 16px; padding: 8px 12px 8px 24px; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05); background: #ffffff; }
.custom-search-input :deep(.el-input__inner) { height: 52px; font-size: 16px; }
.search-btn { height: 68px; width: 80px; padding: 0; border-radius: 16px; font-size: 24px; box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3); transition: transform 0.2s, box-shadow 0.2s; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.search-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 16px rgba(37, 99, 235, 0.4); }

/* 容器区域 */
.explore-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  gap: 24px;
  align-items: flex-start;
}

/* 过滤区域 */
.filter-section {
  flex: 0 0 280px;
  background: white;
  border-radius: var(--radius-lg);
  padding: 24px;
  box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
  position: sticky;
  top: 88px;
}

.filter-row {
  margin-bottom: 24px;
}

.filter-row:last-child {
  margin-bottom: 0;
}

.filter-label {
  display: block;
  font-size: 14px;
  font-weight: 600;
  color: var(--text-main);
  margin-bottom: 12px;
}

.filter-options {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.filter-option {
  padding: 6px 16px;
  border-radius: 20px;
  font-size: 13px;
  color: var(--text-regular);
  background: #F1F5F9;
  cursor: pointer;
  transition: all 0.2s;
  user-select: none;
}

.filter-option:hover {
  background: #E2E8F0;
  color: var(--text-main);
}

.filter-option.active {
  background: var(--primary-color);
  color: white;
  box-shadow: 0 2px 8px rgba(37, 99, 235, 0.3);
}

/* 主内容区 */
.content-section {
  flex: 1;
  min-width: 0;
}

.list-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.result-count {
  font-size: 14px;
  color: var(--text-regular);
}

.result-count strong {
  color: var(--primary-color);
  font-weight: 600;
}

/* 新版卡片式样网格 */
.post-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 20px;
  margin-bottom: 32px;
}

/* ================= 导入首页 Modern Card 样式 ================= */
.item-card-modern {
  background: var(--card-bg, #fff);
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0,0,0,0.05);
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  cursor: pointer;
  display: flex;
  flex-direction: column;
  height: 100%;
  border: 1px solid rgba(0,0,0,0.03);
}
.item-card-modern:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 24px rgba(0,0,0,0.08);
}
.card-img-box {
  position: relative;
  height: 200px;
  overflow: hidden;
  background: #f8fafc;
}
.card-img-box .el-image {
  width: 100%;
  height: 100%;
  transition: transform 0.5s ease;
}
.item-card-modern:hover .card-img-box .el-image {
  transform: scale(1.05);
}
.image-placeholder-modern {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 40px;
  color: #cbd5e1;
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
}

.card-tags {
  position: absolute;
  top: 12px;
  left: 12px;
  display: flex;
  gap: 8px;
  z-index: 2;
}
.type-tag, .status-tag {
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
  backdrop-filter: blur(8px);
  letter-spacing: 0.5px;
}
.type-tag.lost { background: rgba(239, 68, 68, 0.9); color: white; }
.type-tag.found { background: rgba(16, 185, 129, 0.9); color: white; }
.status-tag { background: rgba(0, 0, 0, 0.6); color: white; }
.status-tag.resolved { background: rgba(245, 158, 11, 0.9); }

.card-hover-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  opacity: 0;
  transition: all 0.3s ease;
  z-index: 3;
}
.item-card-modern:hover .card-hover-overlay {
  opacity: 1;
}

.card-info {
  padding: 16px;
  display: flex;
  flex-direction: column;
  flex: 1;
}

.info-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
  font-size: 12px;
}
.category-text {
  color: var(--text-regular);
  background: #f1f5f9;
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 12px;
}
.time-text { color: #94a3b8; }

.item-title {
  margin: 0 0 8px;
  font-size: 16px;
  font-weight: 600;
  color: var(--text-main);
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.item-location {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: 13px;
  color: #64748b;
  margin-bottom: auto;
}

.card-divider {
  height: 1px;
  background: #f1f5f9;
  margin: 16px 0;
}

.card-user {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.user-avatar-wrap {
  display: flex;
  align-items: center;
  gap: 8px;
}
.user-name {
  font-size: 13px;
  color: #475569;
  font-weight: 500;
}
.contact-btn {
  font-size: 12px;
  padding: 4px 12px;
  height: auto;
}

.pagination-container {
  display: flex;
  justify-content: center;
  margin-top: 32px;
  padding: 24px 0;
}

/* 响应式调整 */
@media (max-width: 768px) {
  .explore-container {
    flex-direction: column;
  }
  
  .filter-section {
    flex: none;
    width: 100%;
    position: static;
    margin-bottom: 24px;
  }
  
  .explore-header {
    padding: 32px 16px;
  }
  
  .header-content h1 {
    font-size: 28px;
  }
}
</style>
