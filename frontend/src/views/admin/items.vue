<template>
  <div class="items-page">
    <!-- 批量操作与搜索栏并排 -->
    <div class="search-bar">
      <el-input
        v-model="searchForm.keyword"
        placeholder="搜索标题、发布者..."
        clearable
        style="width: 280px"
      />
      <el-select v-model="searchForm.type" placeholder="类型" clearable style="width: 120px">
        <el-option label="寻物" value="lost" />
        <el-option label="招领" value="found" />
      </el-select>
      <el-select v-model="searchForm.status" placeholder="状态" clearable style="width: 120px">
        <el-option label="进行中" value="pending" />
        <el-option label="已解决" value="resolved" />
      </el-select>
      <el-button type="primary" @click="handleSearch">
        <el-icon><Search /></el-icon>搜索
      </el-button>
      <el-button type="danger" :disabled="selectedIds.length === 0" @click="batchDelete">
        <el-icon><Delete /></el-icon>批量删除 ({{ selectedIds.length }})
      </el-button>
    </div>

    <!-- 数据表格 -->
    <el-table :data="itemList" v-loading="loading" stripe @selection-change="handleSelectionChange">
      <el-table-column type="selection" width="55" />
      <el-table-column prop="title" label="物品信息" min-width="250">
        <template #default="{ row }">
          <div class="item-info-cell">
            <el-image 
              class="item-thumb" 
              :src="row.images?.[0]" 
              fit="cover"
            >
              <template #error>
                <div class="thumb-placeholder"><el-icon><Picture /></el-icon></div>
              </template>
            </el-image>
            <div class="item-desc">
              <span class="item-title">{{ row.title }}</span>
              <el-tag :type="row.type === 'lost' ? 'danger' : 'success'" size="small">
                {{ row.type === 'lost' ? '寻物' : '招领' }}
              </el-tag>
            </div>
          </div>
        </template>
      </el-table-column>
      <el-table-column prop="category" label="分类" width="100" />
      <el-table-column label="发布者" width="160">
        <template #default="{ row }">
          <div class="author-cell">
            <el-avatar :size="24" :src="row.authorAvatar" />
            <span>{{ row.authorName || '匿名用户' }}</span>
          </div>
        </template>
      </el-table-column>
      <el-table-column prop="location" label="地点" width="150" show-overflow-tooltip>
        <template #default="{ row }">
          <el-icon><Location /></el-icon> {{ row.location || '-' }}
        </template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <span class="status-dot" :class="row.status"></span>
          {{ row.status === 'resolved' ? '已解决' : '进行中' }}
        </template>
      </el-table-column>
      <el-table-column prop="createdAt" label="发布时间" width="160">
        <template #default="{ row }">
          {{ row.createdAt.substring(0, 16).replace('T', ' ') }}
        </template>
      </el-table-column>
      <el-table-column label="操作" width="180" fixed="right">
        <template #default="{ row }">
          <el-button type="primary" link @click="viewDetail(row)">详情</el-button>
          <el-button type="success" link @click="resolveItem(row)" v-if="row.status === 'pending'">
            解决
          </el-button>
          <el-button type="danger" link @click="deleteItem(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 分页 -->
    <div class="pagination-wrapper">
      <el-pagination
        v-model:current-page="searchForm.page"
        v-model:page-size="searchForm.pageSize"
        :total="total"
        :page-sizes="[10, 20, 50]"
        layout="total, sizes, prev, pager, next"
        @size-change="handleSearch"
        @current-change="handleSearch"
        background
      />
    </div>

    <!-- 详情弹窗 -->
    <el-dialog v-model="detailVisible" title="物品详细信息" width="650px" top="5vh">
      <div v-if="currentItem" class="detail-wrapper">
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
        
        <el-descriptions :column="2" border>
          <el-descriptions-item label="物品标题" :span="2">{{ currentItem.title }}</el-descriptions-item>
          <el-descriptions-item label="类型">
            <el-tag :type="currentItem.type === 'lost' ? 'danger' : 'success'" size="small">
              {{ currentItem.type === 'lost' ? '寻物' : '招领' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="分类">{{ currentItem.category }}</el-descriptions-item>
          <el-descriptions-item label="发布地点">{{ currentItem.location || '未知' }}</el-descriptions-item>
          <el-descriptions-item label="联系方式">{{ currentItem.contact || '-' }}</el-descriptions-item>
          <el-descriptions-item label="发布者" :span="2">
            <div class="author-cell">
              <el-avatar :size="24" :src="currentItem.authorAvatar" />
              <span>{{ currentItem.authorName || '匿名用户' }}</span>
            </div>
          </el-descriptions-item>
          <el-descriptions-item label="发布时间">{{ currentItem.createdAt.replace('T', ' ') }}</el-descriptions-item>
          <el-descriptions-item label="当前状态">
            <el-tag :type="currentItem.status === 'resolved' ? 'success' : 'warning'" size="small">
              {{ currentItem.status === 'resolved' ? '已解决' : '进行中' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="详细描述" :span="2">
            <div class="detail-desc">{{ currentItem.description || '无详细描述' }}</div>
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
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Delete, Picture, Location } from '@element-plus/icons-vue'
import { getAllItems, updateItemStatus, deleteItem as deleteItemApi, batchDeleteItems } from '@/api/admin'

const loading = ref(false)
const itemList = ref([])
const total = ref(0)
const detailVisible = ref(false)
const currentItem = ref(null)
const selectedIds = ref([])

const searchForm = reactive({
  keyword: '',
  type: '',
  status: '',
  page: 1,
  pageSize: 10,
})

const fetchItems = async () => {
  loading.value = true
  try {
    const res = await getAllItems(searchForm)
    itemList.value = res.records
    total.value = res.total
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  searchForm.page = 1
  fetchItems()
}

const viewDetail = (row) => {
  currentItem.value = row
  detailVisible.value = true
}

const resolveItem = (row) => {
  ElMessageBox.confirm(`确定将"${row.title}"标记为已解决吗？`, '确认', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'success',
  }).then(async () => {
    await updateItemStatus(row.id, 'resolved')
    ElMessage.success('操作成功')
    fetchItems()
  })
}

const deleteItem = (row) => {
  ElMessageBox.confirm(`确定要删除"${row.title}"吗？`, '确认', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    await deleteItemApi(row.id)
    ElMessage.success('删除成功')
    fetchItems()
  })
}

const handleSelectionChange = (val) => {
  selectedIds.value = val.map(item => item.id)
}

const batchDelete = () => {
  if (selectedIds.value.length === 0) return
  ElMessageBox.confirm(`确认删除已选的 ${selectedIds.value.length} 个物品吗？`, '确认', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning',
  }).then(async () => {
    await batchDeleteItems(selectedIds.value)
    ElMessage.success('批量删除成功')
    fetchItems()
  })
}

onMounted(() => {
  fetchItems()
})
</script>

<style scoped>
.items-page {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.6);
  border-radius: 20px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.04);
}

.search-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

/* 玻璃态表格嵌套适配 */
:deep(.el-table) {
  background-color: transparent;
  --el-table-border-color: rgba(226, 232, 240, 0.5);
  --el-table-header-bg-color: rgba(248, 250, 252, 0.6);
  --el-table-row-hover-bg-color: rgba(241, 245, 249, 0.8);
}
:deep(.el-table tr) {
  background-color: transparent !important;
}
:deep(.el-table th.el-table__cell) {
  background-color: var(--el-table-header-bg-color) !important;
  color: #475569;
  font-weight: 600;
  border-bottom: 1px solid var(--el-table-border-color);
}
:deep(.el-table td.el-table__cell) {
  border-bottom: 1px solid var(--el-table-border-color);
  background-color: transparent !important;
}
:deep(.el-table--striped .el-table__body tr.el-table__row--striped td.el-table__cell) {
  background: rgba(248, 250, 252, 0.4) !important;
}
:deep(.el-table::before) {
  display: none;
}

.item-info-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.item-thumb {
  width: 48px;
  height: 48px;
  border-radius: 8px;
  background: #F1F5F9;
  flex-shrink: 0;
}

.thumb-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #94A3B8;
  font-size: 20px;
}

.item-desc {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.item-title {
  font-weight: 600;
  color: #1E293B;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.author-cell {
  display: flex;
  align-items: center;
  gap: 8px;
}

.status-dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  margin-right: 6px;
}

.status-dot.pending {
  background: #F59E0B;
}

.status-dot.resolved {
  background: #10B981;
}

.pagination-wrapper {
  display: flex;
  justify-content: flex-end;
  margin-top: 24px;
}

.detail-wrapper {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.detail-images {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.detail-img {
  width: 120px;
  height: 120px;
  border-radius: 8px;
  cursor: pointer;
}

.detail-desc {
  white-space: pre-wrap;
  line-height: 1.6;
  color: #475569;
}
</style>
