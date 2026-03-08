<template>
  <div class="users-page">
    <!-- 页面标题 -->
    <div class="page-title-bar">
      <h2>用户管理</h2>
      <span class="subtitle">共 {{ total }} 位注册用户</span>
    </div>

    <!-- 搜索栏 -->
    <div class="search-bar">
      <el-input
        v-model="searchForm.keyword"
        placeholder="搜索用户名或昵称..."
        clearable
        style="width: 300px"
        @keyup.enter="handleSearch"
      >
        <template #prefix>
          <el-icon><Search /></el-icon>
        </template>
      </el-input>
      <el-button type="primary" @click="handleSearch">搜索</el-button>
      <el-button type="success" @click="showAddAdminDialog">
        <el-icon><Plus /></el-icon>添加管理员
      </el-button>
    </div>

    <!-- 用户表格 -->
    <el-table :data="userList" v-loading="loading" stripe>
      <el-table-column type="index" label="#" width="50" />
      <el-table-column label="用户" min-width="200">
        <template #default="{ row }">
          <div class="user-cell">
            <el-avatar :size="36" :src="row.avatar" />
            <div class="user-info">
              <span class="user-name">{{ row.nickname }}</span>
              <span class="user-sub">@{{ row.username }}</span>
            </div>
          </div>
        </template>
      </el-table-column>
      <el-table-column label="角色" width="100">
        <template #default="{ row }">
          <el-tag :type="row.role === 'admin' ? 'danger' : 'primary'" size="small">
            {{ row.role === 'admin' ? '管理员' : '普通用户' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="phone" label="手机号" width="140">
        <template #default="{ row }">
          {{ row.phone || '-' }}
        </template>
      </el-table-column>
      <el-table-column prop="email" label="邮箱" width="180">
        <template #default="{ row }">
          {{ row.email || '-' }}
        </template>
      </el-table-column>
      <el-table-column label="状态" width="90">
        <template #default="{ row }">
          <el-tag :type="row.status === 1 ? 'success' : 'info'" size="small">
            {{ row.status === 1 ? '正常' : '已禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="createdAt" label="注册时间" width="160" />
      <el-table-column label="操作" width="160" fixed="right">
        <template #default="{ row }">
          <el-button
            v-if="row.status === 1"
            type="warning"
            link
            @click="toggleStatus(row, 0)"
          >禁用</el-button>
          <el-button
            v-else
            type="success"
            link
            @click="toggleStatus(row, 1)"
          >启用</el-button>
          <el-button
            type="danger"
            link
            @click="handleDeleteUser(row)"
          >删除</el-button>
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
        @size-change="fetchUsers"
        @current-change="fetchUsers"
        background
      />
    </div>
    <!-- 添加管理员弹窗 -->
    <el-dialog v-model="adminDialogVisible" title="添加管理员" width="500px">
      <el-form ref="adminFormRef" :model="adminForm" :rules="adminRules" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="adminForm.username" placeholder="请输入管理员登录账号" />
        </el-form-item>
        <el-form-item label="昵称" prop="nickname">
          <el-input v-model="adminForm.nickname" placeholder="请输入管理员显示昵称" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="adminForm.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-form-item label="确认密码" prop="confirmPassword">
          <el-input v-model="adminForm.confirmPassword" type="password" placeholder="请再次输入密码" show-password />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="adminDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitAdminForm" :loading="submitting">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Plus } from '@element-plus/icons-vue'
import { getUsers, updateUserStatus, createAdminUser, deleteUser } from '@/api/admin'

const loading = ref(false)
const userList = ref([])
const total = ref(0)

const searchForm = reactive({
  keyword: '',
  page: 1,
  pageSize: 10,
})

// 获取用户列表
const fetchUsers = async () => {
  loading.value = true
  try {
    const res = await getUsers(searchForm)
    userList.value = res.records
    total.value = res.total
  } finally {
    loading.value = false
  }
}

// 搜索
const handleSearch = () => {
  searchForm.page = 1
  fetchUsers()
}

// 启用/禁用用户
const toggleStatus = (row, status) => {
  const action = status === 0 ? '禁用' : '启用'
  ElMessageBox.confirm(`确定要${action}用户"${row.nickname}"吗？`, '确认', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: status === 0 ? 'warning' : 'success',
  }).then(async () => {
    await updateUserStatus(row.id, status)
    ElMessage.success(`${action}成功`)
    fetchUsers()
  })
}

// 删除用户
const handleDeleteUser = (row) => {
  ElMessageBox.confirm(`确定要彻底删除用户"${row.nickname}"吗？此操作不可逆！`, '危险确认', {
    confirmButtonText: '确定删除',
    cancelButtonText: '取消',
    type: 'error',
  }).then(async () => {
    await deleteUser(row.id)
    ElMessage.success('用户已删除')
    fetchUsers()
  })
}

// ------- 添加管理员逻辑 -------
const adminDialogVisible = ref(false)
const adminFormRef = ref(null)
const submitting = ref(false)

const adminForm = reactive({
  username: '',
  nickname: '',
  password: '',
  confirmPassword: ''
})

const validatePass2 = (rule, value, callback) => {
  if (value === '') {
    callback(new Error('请再次确认密码'))
  } else if (value !== adminForm.password) {
    callback(new Error('两次输入密码不一致!'))
  } else {
    callback()
  }
}

const adminRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  nickname: [{ required: true, message: '请输入昵称', trigger: 'blur' }],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度不能少于 6 个字符', trigger: 'blur' }
  ],
  confirmPassword: [{ required: true, validator: validatePass2, trigger: 'blur' }]
}

const showAddAdminDialog = () => {
  adminForm.username = ''
  adminForm.nickname = ''
  adminForm.password = ''
  adminForm.confirmPassword = ''
  adminDialogVisible.value = true
  if (adminFormRef.value) {
    adminFormRef.value.clearValidate()
  }
}

const submitAdminForm = async () => {
  if (!adminFormRef.value) return
  await adminFormRef.value.validate(async (valid) => {
    if (valid) {
      submitting.value = true
      try {
        await createAdminUser({
          username: adminForm.username,
          nickname: adminForm.nickname,
          password: adminForm.password
        })
        ElMessage.success('管理员添加成功')
        adminDialogVisible.value = false
        fetchUsers()
      } finally {
        submitting.value = false
      }
    }
  })
}

onMounted(() => {
  fetchUsers()
})
</script>

<style scoped>
.users-page {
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

/* 用户单元格 */
.user-cell {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-info {
  display: flex;
  flex-direction: column;
}

.user-name {
  font-weight: 600;
  color: #1E293B;
  font-size: 14px;
}

.user-sub {
  font-size: 12px;
  color: #94A3B8;
}

.pagination-wrapper {
  display: flex;
  justify-content: flex-end;
  margin-top: 24px;
}
</style>
