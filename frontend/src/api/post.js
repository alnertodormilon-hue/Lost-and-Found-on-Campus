import request from '@/utils/request'

export const createPost = (data) => {
  return request.post('/posts/create', data)
}

export const getPosts = (params) => {
  return request.get('/posts/search', { params })
}

export const getPostDetail = (id) => {
  return request.get(`/posts/${id}`)
}

export const getRecommendations = (postId) => {
  return request.get('/posts/recommend', { params: { postId } })
}

export const getSuccessCases = () => {
  return request.get('/posts/success-cases')
}

export const getHomeStats = () => {
  return request.get('/posts/stats')
}

export const uploadImage = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return request.post('/upload/image', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
}

export const ocrRecognize = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return request.post('/ai/ocr-recognize', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
}
