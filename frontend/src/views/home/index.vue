<template>
  <div class="home-page">
    <!-- 首屏区域 (含有悬浮卡片的重叠布局) -->
    <div class="hero-wrapper">
      <section class="hero-section">
        
        <!-- 装饰背景图形 (动态扩散发光球体) -->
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
          <h1 class="hero-title">找回丢失的物品</h1>
          <p class="hero-subtitle">连接校园里的失主与拾主，让失物快速回家</p>
          
          <!-- 搜索框与数据概览 (磨砂玻璃面板) -->
          <div class="search-glass-panel">
            <div class="search-box">
              <div class="search-input-flex">
                <el-input
                  v-model="searchForm.keyword"
                  placeholder="搜索物品名称、地点..."
                  size="large"
                  clearable
                  class="custom-search-input"
                  @keyup.enter="handleSearch"
                />
                <el-button type="primary" class="search-btn" @click="handleSearch">
                  <el-icon><Search /></el-icon>
                </el-button>
              </div>
            </div>
            
            <!-- 平台数据概览 -->
            <div class="platform-stats">
              <div class="stat-item">
                <span class="stat-num">{{ platformStats.resolvedCount }}</span>
                <span class="stat-label">已寻回物品</span>
              </div>
              <el-divider direction="vertical" border-style="dashed" />
              <div class="stat-item">
                <span class="stat-num">{{ platformStats.todayNewCount }}</span>
                <span class="stat-label">今日新增</span>
              </div>
              <el-divider direction="vertical" border-style="dashed" />
              <div class="stat-item">
                <span class="stat-num">{{ platformStats.urgentCount }}</span>
                <span class="stat-label">紧急寻物</span>
              </div>
            </div>
            
            <!-- 热门标签 -->
            <div class="quick-tags">
              <span class="tags-label">热门：</span>
              <el-tag
                v-for="tag in hotTags"
                :key="tag"
                class="hot-tag"
                effect="plain"
                round
                @click="searchForm.keyword = tag; handleSearch()"
              >
                {{ tag }}
              </el-tag>
            </div>
          </div>
        </div>
      </section>

      <!-- 快捷操作卡片 (Overlap悬浮层设计) -->
      <section class="quick-actions-overlap">
        <!-- 寻物卡片 -->
        <div class="action-card lost" @click="$router.push('/post/lost')">
          <div class="action-icon-wrapper">
            <el-icon class="action-icon"><ShoppingBag /></el-icon>
            <div class="icon-bg"></div>
          </div>
          <div class="action-content">
            <h3>我要寻物</h3>
            <p>丢失了物品？发布寻物信息</p>
          </div>
          <div class="action-go">
            <el-icon><ArrowRight /></el-icon>
          </div>
        </div>
        
        <!-- 招领卡片 -->
        <div class="action-card found" @click="$router.push('/post/found')">
          <div class="action-icon-wrapper">
            <el-icon class="action-icon"><Present /></el-icon>
            <div class="icon-bg"></div>
          </div>
          <div class="action-content">
            <h3>我要招领</h3>
            <p>捡到物品？发布招领信息</p>
          </div>
          <div class="action-go">
            <el-icon><ArrowRight /></el-icon>
          </div>
        </div>
      </section>
    </div>

    <!-- 主体内容区 -->
    <div class="main-container">
      <!-- 滚动公告栏 -->
      <div class="notice-bar">
        <div class="notice-icon">
          <el-icon><BellFilled /></el-icon>
        </div>
        <div class="notice-content">
          <div class="notice-scroll">
            <span>💡 提示：近期在图书馆二楼遗失校园卡的同学，请携带有照片的证件前往一楼总服务台认领。</span>
            <span class="notice-spacer"></span>
            <span>📢 公告：平台新增“急寻”功能，丢失贵重物品可一键加急展示。</span>
          </div>
        </div>
      </div>

      <!-- 分类金刚区导航 (Kingkong Area) -->
      <section class="category-kingkong">
        <div class="kingkong-item" @click="quickSearchCategory('校园卡')">
          <div class="kk-icon-wrapper color-blue">
            <el-icon><Postcard /></el-icon>
          </div>
          <span>校园卡/证件</span>
        </div>
        <div class="kingkong-item" @click="quickSearchCategory('数码产品')">
          <div class="kk-icon-wrapper color-orange">
            <el-icon><Iphone /></el-icon>
          </div>
          <span>数码产品</span>
        </div>
        <div class="kingkong-item" @click="quickSearchCategory('钱包')">
          <div class="kk-icon-wrapper color-green">
            <el-icon><Wallet /></el-icon>
          </div>
          <span>钱包/现金</span>
        </div>
        <div class="kingkong-item" @click="quickSearchCategory('日用品')">
          <div class="kk-icon-wrapper color-purple">
            <el-icon><ShoppingBag /></el-icon>
          </div>
          <span>日用品/伞</span>
        </div>
        <div class="kingkong-item" @click="quickSearchCategory('钥匙')">
          <div class="kk-icon-wrapper color-red">
            <el-icon><Key /></el-icon>
          </div>
          <span>钥匙/其他</span>
        </div>
      </section>

      <!-- 急寻物品专区 (横向滚动列表) -->
      <section class="urgent-section" v-if="urgentPosts.length > 0">
        <div class="section-header">
          <div class="header-left">
            <el-icon class="urgent-icon"><WarnTriangleFilled /></el-icon>
            <h2>急寻物品</h2>
            <span class="header-desc">大家一起帮忙找找吧</span>
          </div>
        </div>
        
        <div class="urgent-scroll-wrapper">
          <div class="urgent-track">
            <!-- 急寻卡片 -->
            <div v-for="item in urgentPosts" :key="item.id" class="urgent-card" @click="goDetail(item.id)">
              <div class="urgent-img">
                <el-image :src="item.images?.[0]" fit="cover">
                  <template #error>
                    <div class="image-placeholder"><el-icon><Picture /></el-icon></div>
                  </template>
                </el-image>
                <div class="urgent-badge">急寻</div>
              </div>
              <div class="urgent-info">
                <h4>{{ item.title }}</h4>
                <p class="urgent-location"><el-icon><LocationInformation /></el-icon>{{ item.location }}</p>
                <p class="urgent-time">{{ getRelativeTime(item.createdAt) }}</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 物品发现列表区 -->
      <section class="discover-section">
        <div class="section-header">
          <h2>最新动态</h2>
        </div>
        
        <!-- 新版筛选栏 -->
        <div class="filter-bar">
          <div class="filter-pills">
            <div
              v-for="tab in filterTabs"
              :key="tab.value"
              class="filter-pill"
              :class="{ active: currentFilter === tab.value }"
              @click="currentFilter = tab.value; handleFilterChange()"
            >
              {{ tab.label }}
              <span class="pill-count" v-if="tab.count">{{ tab.count }}</span>
            </div>
          </div>
          
          <div class="filter-actions">
            <!-- 分类下拉选择 -->
            <el-select v-model="searchForm.category" placeholder="所有分类" clearable class="custom-select" style="width: 150px;" @change="handleSearch">
              <template #prefix><el-icon><Filter /></el-icon></template>
              <el-option label="全部分类" value="" />
              <el-option label="校园卡/证件" value="校园卡" />
              <el-option label="数码产品" value="数码产品" />
              <el-option label="钱包/现金" value="钱包" />
              <el-option label="钥匙" value="钥匙" />
              <el-option label="书籍/文具" value="书籍" />
              <el-option label="日用品/伞" value="日用品" />
              <el-option label="其他" value="其他" />
            </el-select>
            
            <!-- 状态切换开关 -->
            <div class="status-toggle">
              <span class="toggle-label">仅看未解决</span>
              <el-switch v-model="onlyUnresolved" @change="handleStatusToggle" active-color="#2563EB" />
            </div>
          </div>
        </div>

        <!-- 物品列表网格视图 -->
        <div class="items-grid-wrapper" v-loading="loading">
          <el-empty v-if="!postList.length && !loading" description="抱歉，没有找到相关物品" image-size="200">
            <el-button type="primary" round @click="resetFilter">清除所有筛选</el-button>
          </el-empty>

          <div v-else class="items-grid">
            <div
              v-for="item in postList"
              :key="item.id"
              class="item-card-modern"
              @click="goDetail(item.id)"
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
                  <el-button circle type="primary" @click.stop="mockShare(item)"><el-icon><Share /></el-icon></el-button>
                  <el-button circle @click.stop="goDetail(item.id)"><el-icon><View /></el-icon></el-button>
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

          <!-- 底部分页插件 -->
          <div class="pagination-container" v-if="total > 0">
            <el-pagination
              v-model:current-page="searchForm.page"
              v-model:page-size="searchForm.pageSize"
              :total="total"
              layout="prev, pager, next"
              @current-change="handleSearch"
              background
            />
          </div>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { 
  Search, ArrowRight, Location, BellFilled, WarnTriangleFilled, 
  LocationInformation, Picture, Filter, PictureFilled, Share, View, ShoppingBag, Present,
  Postcard, Iphone, Wallet, Headset, Key
} from '@element-plus/icons-vue'
import { getPosts, getHomeStats } from '@/api/post'
import { getRelativeTime } from '@/utils/common'

const router = useRouter()
const loading = ref(false)
const postList = ref([]) // 帖子列表
const total = ref(0) // 总数
const currentFilter = ref('all') // 当前过滤器
const onlyUnresolved = ref(true) // 默认仅看未解决的状态

// 真实的急寻物品数据源
const urgentPosts = ref([])

// 平台数据概览状态
const platformStats = reactive({
  resolvedCount: 0,
  todayNewCount: 0,
  urgentCount: 0
})

// 搜索表单状态，用于管理列表条件
const searchForm = reactive({
  keyword: '',
  type: 'all',
  category: '',
  status: 'pending', // 初始默认查看进行中
  page: 1,
  pageSize: 12,
})

const hotTags = ['校园卡', '手机', '钱包', '耳机', '钥匙']

// 过滤器选项配置
const filterTabs = [
  { label: '全部看', value: 'all', count: 0 }, 
  { label: '寻物启事', value: 'lost', count: 0 },
  { label: '失物招领', value: 'found', count: 0 },
]

// 获取帖子列表主方法
const fetchPosts = async () => {
  loading.value = true
  try {
    const params = { ...searchForm }
    // 移除无意义的查询条件减轻服务端压力
    if (params.type === 'all') delete params.type
    if (params.status === 'all') delete params.status
    if (!params.category) delete params.category
    
    const res = await getPosts(params)
    postList.value = res.records
    total.value = res.total
    
    // 手动填充当前分类记录数以便展示UI (真实的需由服务端统计接口返回)
    if(params.type === undefined) {
      filterTabs[0].count = res.total
      filterTabs[1].count = Math.floor(res.total * 0.6)
      filterTabs[2].count = res.total - filterTabs[1].count
    }
  } catch (error) {
    console.error('获取列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 跳转去大厅
const handleSearch = () => {
  const query = {}
  if (searchForm.keyword) query.keyword = searchForm.keyword
  if (searchForm.category) query.category = searchForm.category
  if (currentFilter.value && currentFilter.value !== 'all') query.type = currentFilter.value
  if (onlyUnresolved.value) query.status = 'pending'
  
  router.push({ path: '/lobby', query })
}

// 金刚区：快速触发分类搜索
const quickSearchCategory = (categoryName) => {
  router.push({ path: '/lobby', query: { category: categoryName } })
}

// 处理Tab切换事件 (跳转发现大厅)
const handleFilterChange = () => {
  handleSearch()
}

// 处理"仅看未解决"状态切换
const handleStatusToggle = (val) => {
  onlyUnresolved.value = val
  handleSearch()
}

// 重置所有搜索与筛选条件
const resetFilter = () => {
  searchForm.keyword = ''
  searchForm.category = ''
  currentFilter.value = 'all'
  onlyUnresolved.value = false
  handleSearch()
}

// 跳转到详情页面
const goDetail = (id) => {
  router.push(`/detail/${id}`)
}

// 供页面模拟点击分享调用的方法
const mockShare = (item) => {
  ElMessage.success(`已生成 ${item.title} 的专属分享链接`)
}

// 获取急寻列表主方法
const fetchUrgentPosts = async () => {
  try {
    const res = await getPosts({
      isUrgent: 1,
      status: 'pending',
      type: 'lost',
      page: 1,
      pageSize: 8
    })
    urgentPosts.value = res.records || []
  } catch (error) {
    console.error('获取急寻列表失败:', error)
  }
}

// 获取平台数据概览主方法
const fetchPlatformStats = async () => {
  try {
    const res = await getHomeStats()
    if (res) {
      platformStats.resolvedCount = res.resolvedCount || 0
      platformStats.todayNewCount = res.todayNewCount || 0
      platformStats.urgentCount = res.urgentCount || 0
    }
  } catch (error) {
    console.error('获取平台统计数据失败:', error)
  }
}

// 生命周期挂载时拉取初始化数据
onMounted(() => {
  fetchPosts()
  fetchUrgentPosts()
  fetchPlatformStats()
})
</script>

<style scoped>
/* 全局CSS变量定义 */
.home-page {
  --primary-color: #2563EB;
  --primary-light: #EFF6FF;
  --danger-color: #EF4444;
  --success-color: #10B981;
  --text-main: #1E293B;
  --text-regular: #475569;
  --text-light: #94A3B8;
  --bg-color: #F8FAFC;
  --card-bg: #FFFFFF;
  --border-color: #E2E8F0;
  --radius-lg: 20px;
  --radius-md: 16px;
  --radius-sm: 12px;
  
  min-height: 100vh;
  background-color: var(--bg-color);
  padding-bottom: 60px;
}

/* ================= 头部 Hero 区域 (Overlap Layout) ================= */
.hero-wrapper {
  position: relative;
  margin-bottom: 80px; /* 预留给下方悬浮卡片的位移空间 */
}

.hero-section {
  position: relative;
  background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 50%, #3B82F6 100%);
  padding: 80px 20px 140px; /* 下边界加高以兼容 Overlay 容错 */
  text-align: center;
  color: white;
  overflow: hidden;
  border-radius: 36px;
  margin: 16px;
  box-shadow: 0 10px 40px rgba(37, 99, 235, 0.15);
}

/* 首屏柔和光晕装饰 */
.hero-bg-shapes {
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0.8;
}
.shape {
  position: absolute;
  border-radius: 50%;
  filter: blur(80px);
  animation: float-blob 12s infinite alternate cubic-bezier(0.45, 0, 0.55, 1);
}

@keyframes float-blob {
  0% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(40px, -40px) scale(1.1); }
  100% { transform: translate(-40px, 40px) scale(0.9); }
}

.shape-1 {
  width: 500px;
  height: 500px;
  background: rgba(147, 197, 253, 0.3);
  top: -100px;
  left: -100px;
}
.shape-2 {
  width: 400px;
  height: 400px;
  background: rgba(96, 165, 250, 0.4);
  bottom: -50px;
  right: -50px;
  animation-delay: -4s;
}
.shape-3 {
  width: 300px;
  height: 300px;
  background: rgba(59, 130, 246, 0.4);
  top: 20%;
  right: 20%;
  animation-delay: -8s;
}
.shape-4 {
  width: 350px;
  height: 350px;
  background: rgba(29, 78, 216, 0.3);
  bottom: 10%;
  left: 30%;
  animation-delay: -2s;
}

/* 悬浮玻璃装饰部件 */
.hero-decor {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 350px;
  pointer-events: none;
  z-index: 5;
}
.left-decor { left: 0; }
.right-decor { right: 0; }

.glass-element {
  position: absolute;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.2), rgba(255, 255, 255, 0.02));
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
  animation: float-obj 8s infinite ease-in-out alternate;
}

@keyframes float-obj {
  0% { transform: translateY(0) rotate(var(--rot, 0deg)); }
  100% { transform: translateY(-30px) rotate(var(--rot, 0deg)); }
}

.glass-circle {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  top: 15%;
  left: 20%;
  animation-delay: -2s;
}
.glass-capsule {
  width: 160px;
  height: 56px;
  border-radius: 28px;
  bottom: 35%;
  left: 45%;
  --rot: -15deg;
  animation-duration: 10s;
}
.glass-card {
  width: 140px;
  height: 160px;
  border-radius: 24px;
  top: 10%;
  right: 25%;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  --rot: 12deg;
  animation-delay: -1s;
}
.mini-line {
  height: 12px;
  background: rgba(255, 255, 255, 0.4);
  border-radius: 6px;
  width: 100%;
}
.mini-line.short { width: 50%; }
.glass-ring {
  width: 130px;
  height: 130px;
  border-radius: 50%;
  border: 12px solid rgba(255, 255, 255, 0.2);
  background: transparent;
  backdrop-filter: none;
  box-shadow: none;
  bottom: 30%;
  right: 40%;
  --rot: 8deg;
  animation-duration: 9s;
}

/* 核心内容布局层 */
.hero-content {
  position: relative;
  z-index: 10;
  max-width: 800px;
  margin: 0 auto;
}

.hero-title {
  font-size: 44px;
  font-weight: 800;
  letter-spacing: -1px;
  margin-bottom: 16px;
  text-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.hero-subtitle {
  font-size: 18px;
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 40px;
  font-weight: 300;
}

/* 搜索框外部面板-玻璃质感 */
.search-glass-panel {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 24px;
  padding: 32px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
}

.search-box {
  margin-bottom: 24px;
}
.search-input-flex {
  display: flex;
  align-items: center;
  gap: 12px;
}
.custom-search-input {
  flex: 1;
}
.custom-search-input :deep(.el-input__wrapper) {
  border-radius: 16px;
  padding: 8px 12px 8px 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
  background: #ffffff;
}
.custom-search-input :deep(.el-input__inner) {
  height: 52px;
  font-size: 16px;
}

.search-btn {
  height: 68px;
  width: 80px;
  padding: 0;
  border-radius: 16px;
  font-size: 24px;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
  transition: transform 0.2s, box-shadow 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.search-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 16px rgba(37, 99, 235, 0.4);
}
.search-btn:hover {
  transform: translateY(-2px);
}

/* 统计数据条展示区域 */
.platform-stats {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 32px;
  margin-bottom: 24px;
}
.platform-stats :deep(.el-divider) {
  border-color: rgba(255,255,255,0.3);
  height: 30px;
}
.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}
.stat-num {
  font-size: 24px;
  font-weight: 700;
  color: #fff;
  line-height: 1.2;
}
.stat-label {
  font-size: 13px;
  color: rgba(255, 255, 255, 0.7);
  margin-top: 4px;
}

/* 热门搜索标签排版 */
.quick-tags {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}
.tags-label {
  font-size: 14px;
  color: rgba(255, 255, 255, 0.8);
}
.hot-tag {
  background: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  padding: 0 16px;
  height: 30px;
  line-height: 28px;
  border-radius: 15px;
  cursor: pointer;
  transition: all 0.3s;
}
.hot-tag:hover {
  background: rgba(255, 255, 255, 0.3);
  transform: translateY(-1px);
}

/* ================= 快捷操作功能入口(悬浮在上放背景上) ================= */
.quick-actions-overlap {
  position: absolute;
  bottom: -60px; /* 覆盖至蓝色区域的下部 */
  left: 0;
  right: 0;
  max-width: 1000px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  padding: 0 20px;
  z-index: 20;
}

.action-card {
  background: var(--card-bg);
  border-radius: 20px;
  padding: 30px;
  display: flex;
  align-items: center;
  gap: 20px;
  box-shadow: 0 16px 32px -12px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  border: 1px solid rgba(0,0,0,0.02);
  position: relative;
  overflow: hidden;
}
/* 给卡片注入一点底层的高级微渐变色，Hover时显得更加通透 */
.action-card::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.8) 100%);
  opacity: 0;
  transition: opacity 0.4s;
  z-index: 0;
}
.action-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 25px 50px -12px rgba(37, 99, 235, 0.25);
  border-color: rgba(37, 99, 235, 0.1);
}
.action-card:hover::before {
  opacity: 1;
}

.action-icon-wrapper {
  position: relative;
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2;
}
.icon-bg {
  position: absolute;
  inset: 0;
  border-radius: 16px;
  transform: rotate(-10deg);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.action-card:hover .icon-bg {
  transform: rotate(0deg) scale(1.1);
}
.action-icon {
  font-size: 28px;
  position: relative;
  z-index: 2;
  transition: transform 0.4s;
}
.action-card:hover .action-icon {
  transform: scale(1.1);
}

/* 根据类型配色的图标样式 */
.action-card.lost .icon-bg { background: rgba(239, 68, 68, 0.1); }
.action-card.lost .action-icon { color: var(--danger-color); }
.action-card.found .icon-bg { background: rgba(16, 185, 129, 0.1); }
.action-card.found .action-icon { color: var(--success-color); }

.action-content { flex: 1; z-index: 2; }
.action-content h3 {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-main);
  margin-bottom: 6px;
}
.action-content p {
  font-size: 14px;
  color: var(--text-regular);
}

/* 箭头小组件跳转指向区 */
.action-go {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--bg-color);
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--text-regular);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  z-index: 2;
}
.action-card:hover .action-go {
  background: var(--primary-color);
  color: white;
  transform: translateX(6px) scale(1.1);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
}

/* ================= 页面主体容器 (含资讯/列表) ================= */
.main-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
}

/* 横向走马灯公告栏 */
.notice-bar {
  background: #FFFBEB;
  border: 1px solid #FEF3C7;
  border-radius: 12px;
  padding: 12px 20px;
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 40px;
  color: #B45309;
}
.notice-icon {
  font-size: 18px;
  color: #F59E0B;
}
.notice-content {
  flex: 1;
  overflow: hidden;
  font-size: 14px;
  white-space: nowrap;
}
.notice-scroll {
  display: inline-block;
  animation: scrollLeft 20s linear infinite;
}
.notice-spacer {
  display: inline-block;
  width: 50px;
}
@keyframes scrollLeft {
  0% { transform: translateX(10%); }
  100% { transform: translateX(-100%); }
}

/* ================= 分类金刚区导航 ================= */
.category-kingkong {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 40px;
  margin-bottom: 48px;
  padding: 0 20px;
  flex-wrap: wrap;
}

.kingkong-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  width: 80px;
  transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.kingkong-item:hover {
  transform: translateY(-6px);
}

.kk-icon-wrapper {
  width: 60px;
  height: 60px;
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  color: white;
  box-shadow: 0 8px 16px -4px rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
}
.kingkong-item:hover .kk-icon-wrapper {
  box-shadow: 0 12px 24px -6px rgba(0, 0, 0, 0.2);
}

/* 金刚区图标配色 */
.color-blue { background: linear-gradient(135deg, #60A5FA, #2563EB); box-shadow: 0 8px 16px -4px rgba(37,99,235,0.4); }
.color-orange { background: linear-gradient(135deg, #FDBA74, #EA580C); box-shadow: 0 8px 16px -4px rgba(234,88,12,0.4); }
.color-green { background: linear-gradient(135deg, #6EE7B7, #059669); box-shadow: 0 8px 16px -4px rgba(5,150,105,0.4); }
.color-purple { background: linear-gradient(135deg, #C084FC, #7E22CE); box-shadow: 0 8px 16px -4px rgba(126,34,206,0.4); }
.color-red { background: linear-gradient(135deg, #FCA5A5, #DC2626); box-shadow: 0 8px 16px -4px rgba(220,38,38,0.4); }

.kingkong-item span {
  font-size: 14px;
  font-weight: 500;
  color: var(--text-regular);
  transition: color 0.3s;
}
.kingkong-item:hover span {
  color: var(--text-main);
  font-weight: 600;
}

/* 通用模块头部重用类 */
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.section-header h2 {
  font-size: 24px;
  font-weight: 800;
  color: var(--text-main);
  position: relative;
  display: inline-block;
}
/* 给标题下方加一条强调装饰线 */
.section-header h2::after {
  content: '';
  position: absolute;
  bottom: -4px;
  left: 0;
  width: 40px;
  height: 4px;
  background: var(--primary-color);
  border-radius: 2px;
}
.header-left {
  display: flex;
  align-items: baseline;
  gap: 12px;
}
.header-desc {
  font-size: 14px;
  color: var(--text-light);
}

/* ================= 急寻物品区域 ================= */
.urgent-section { margin-bottom: 48px; }
.urgent-icon {
  color: var(--danger-color);
  font-size: 24px;
  transform: translateY(3px);
  animation: pulse-danger 2s infinite;
}
@keyframes pulse-danger {
  0% { transform: translateY(3px) scale(1); filter: drop-shadow(0 0 0 rgba(239, 68, 68, 0)); }
  50% { transform: translateY(3px) scale(1.1); filter: drop-shadow(0 0 6px rgba(239, 68, 68, 0.5)); }
  100% { transform: translateY(3px) scale(1); filter: drop-shadow(0 0 0 rgba(239, 68, 68, 0)); }
}

/* 隐藏横向滚动条保留功能 */
.urgent-scroll-wrapper {
  overflow-x: auto;
  padding-bottom: 20px;
  margin: 0 -10px;
  padding: 0 10px 20px;
  scrollbar-width: none;
}
.urgent-scroll-wrapper::-webkit-scrollbar { display: none; }
.urgent-track {
  display: flex;
  gap: 20px;
  width: max-content;
  padding: 4px; /* 为四周的发光阴影留出空间 */
}

.urgent-card {
  width: 320px;
  background: var(--card-bg);
  border-radius: var(--radius-md);
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  display: flex;
  padding: 12px;
  gap: 16px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
  border: 1px solid #FEF2F2;
  position: relative;
}
/* 危险气息发光态 */
.urgent-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px -8px rgba(239, 68, 68, 0.4);
  border-color: #FCA5A5;
}
.urgent-img {
  position: relative;
  width: 90px;
  height: 90px;
  border-radius: var(--radius-sm);
  overflow: hidden;
  flex-shrink: 0;
}
.urgent-img :deep(.el-image) {
  width: 100%;
  height: 100%;
}
.urgent-badge {
  position: absolute;
  top: 0;
  left: 0;
  background: var(--danger-color);
  color: white;
  font-size: 10px;
  padding: 2px 6px;
  border-bottom-right-radius: 8px;
  font-weight: bold;
}
.urgent-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.urgent-info h4 {
  font-size: 15px;
  color: var(--text-main);
  margin-bottom: 8px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  line-height: 1.4;
}
.urgent-location {
  font-size: 12px;
  color: var(--text-regular);
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 4px;
}
.urgent-time { font-size: 12px; color: var(--text-light); }

/* ================= 筛选功能底座 ================= */
.filter-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 16px;
  background: var(--card-bg);
  border-radius: var(--radius-md);
  margin-bottom: 24px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.02);
}

.filter-pills {
  display: flex;
  background: var(--bg-color);
  padding: 4px;
  border-radius: 30px;
}
.filter-pill {
  padding: 8px 20px;
  border-radius: 20px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text-regular);
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 6px;
}
.filter-pill:hover { color: var(--text-main); }
.filter-pill.active {
  background: white;
  color: var(--primary-color);
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.pill-count {
  background: rgba(0,0,0,0.05);
  font-size: 12px;
  padding: 2px 6px;
  border-radius: 10px;
  color: var(--text-light);
}
.filter-pill.active .pill-count {
  background: var(--primary-light);
  color: var(--primary-color);
}
.filter-actions {
  display: flex;
  align-items: center;
  gap: 16px;
}
.custom-select { width: 140px; }
.custom-select :deep(.el-input__wrapper) {
  border-radius: 20px;
  box-shadow: none;
  background: var(--bg-color);
}
.status-toggle {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  color: var(--text-regular);
}

/* ================= 物品排布网格 (现代风) ================= */
.items-grid-wrapper {
  position: relative;
  min-height: 400px;
}

.items-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 24px;
  margin-bottom: 40px;
}

.item-card-modern {
  background: var(--card-bg);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  border: 1px solid rgba(0,0,0,0.03);
  display: flex;
  flex-direction: column;
}
.item-card-modern:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
}

.card-img-box {
  position: relative;
  height: 200px;
  overflow: hidden;
  background: #F1F5F9;
}
.card-img-box .el-image {
  width: 100%;
  height: 100%;
  transition: transform 0.5s ease;
}
/* 图片悬浮放大效果 */
.item-card-modern:hover .card-img-box .el-image {
  transform: scale(1.08);
}
/* 图片表面扫光效果 */
.card-img-box::after {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 50%;
  height: 100%;
  background: linear-gradient(to right, rgba(255,255,255,0) 0%, rgba(255,255,255,0.3) 50%, rgba(255,255,255,0) 100%);
  transform: skewX(-25deg);
  transition: all 0.75s;
  z-index: 1;
}
.item-card-modern:hover .card-img-box::after {
  left: 150%;
}

.image-placeholder-modern {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  color: #cbd5e1;
}

.card-tags {
  position: absolute;
  top: 12px;
  left: 12px;
  display: flex;
  gap: 6px;
}
.type-tag, .status-tag {
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  backdrop-filter: blur(4px);
}
.type-tag.lost { background: rgba(239, 68, 68, 0.85); color: white; }
.type-tag.found { background: rgba(16, 185, 129, 0.85); color: white; }
.status-tag { background: rgba(255, 255, 255, 0.85); color: var(--text-main); }
.status-tag.resolved { color: var(--success-color); background: rgba(255, 255, 255, 0.95); }

/* 悬停快捷按钮面板 */
.card-hover-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  opacity: 0;
  transition: opacity 0.3s;
}
.item-card-modern:hover .card-hover-overlay { opacity: 1; }

.card-info {
  padding: 16px;
  flex: 1;
  display: flex;
  flex-direction: column;
}
.info-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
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
  font-size: 16px;
  font-weight: 600;
  color: var(--text-main);
  margin-bottom: 8px;
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.item-location {
  font-size: 13px;
  color: var(--text-regular);
  display: flex;
  align-items: flex-start;
  gap: 4px;
  margin-top: auto;
}
.item-location .el-icon { margin-top: 2px; }

.card-divider {
  height: 1px;
  background: var(--border-color);
  margin: 16px 0;
}

/* 物品底层用户栏位 */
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
.user-name { font-size: 13px; color: var(--text-regular); }
.contact-btn { font-size: 12px; }

/* 分页器 */
.pagination-container {
  margin-top: 40px;
  display: flex;
  justify-content: center;
}

/* ================= 响应式调整（针对小于或等于平板设备） ================= */
@media (max-width: 768px) {
  .hero-section { padding: 60px 16px 160px; }
  .hero-title { font-size: 32px; }
  .platform-stats { display: none; /* 移动端屏蔽详细统计以省出控件空间 */ }
  .quick-actions-overlap {
    grid-template-columns: 1fr;
    bottom: -100px;
  }
  .hero-wrapper { margin-bottom: 120px; }
  .filter-bar {
    flex-direction: column;
    align-items: flex-start;
  }
  .filter-pills {
    width: 100%;
    overflow-x: auto;
  }
  .filter-actions {
    width: 100%;
    justify-content: space-between;
  }
}
</style>
