import request from '@/utils/request'

// ============ 物品管理 ============

/** 获取所有物品列表（管理员） */
export const getAllItems = (params) => {
  return request.get('/admin/items', { params })
}

/** 更新物品状态 */
export const updateItemStatus = (id, status) => {
  return request.put(`/admin/items/${id}/status`, { status })
}

/** 删除物品 */
export const deleteItem = (id) => {
  return request.delete(`/admin/items/${id}`)
}

/** 批量删除物品 */
export const batchDeleteItems = (ids) => {
  return request.delete('/admin/items/batch', { data: { ids } })
}

// ============ 统计数据 ============

/** 获取管理后台统计数据 */
export const getStatistics = () => {
  return request.get('/admin/statistics')
}

// ============ 用户管理 ============

/** 获取用户列表 */
export const getUsers = (params) => {
  return request.get('/admin/users', { params })
}

/** 更新用户状态（启用/禁用） */
export const updateUserStatus = (id, status) => {
  return request.put(`/admin/users/${id}/status`, { status })
}

/** 添加管理账户 */
export const createAdminUser = (data) => {
  return request.post('/admin/users/admin', data)
}

/** 删除用户 */
export const deleteUser = (id) => {
  return request.delete(`/admin/users/${id}`)
}

// ============ 找回记录 ============

/** 获取找回记录（已解决物品） */
export const getRecords = (params) => {
  return request.get('/admin/records', { params })
}
