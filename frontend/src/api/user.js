import request from '@/utils/request'

export const getMyPosts = (params) => {
  return request.get('/user/my-posts', { params })
}

export const deletePost = (id) => {
  return request.delete(`/user/my-posts/${id}`)
}

export const getNotifications = () => {
  return request.get('/user/notifications')
}

export const markNotificationsRead = () => {
  return request.post('/user/notifications/read')
}

export const updateProfile = (data) => {
  return request.put('/user/profile', data)
}

export const getUserStats = () => {
  return request.get('/user/stats')
}
