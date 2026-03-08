import request from '@/utils/request'

// 发送私信
export const sendMessage = (data) => {
    return request.post('/messages/send', data)
}

// 获取与某用户的聊天记录
export const getChatHistory = (otherUserId, itemId) => {
    const params = { otherUserId }
    if (itemId) params.itemId = itemId
    return request.get('/messages/chat', { params })
}

// 获取会话列表
export const getConversations = () => {
    return request.get('/messages/conversations')
}

// 标记消息已读
export const markAsRead = (otherUserId) => {
    return request.put('/messages/read', null, { params: { otherUserId } })
}

// 获取未读消息数
export const getUnreadCount = () => {
    return request.get('/messages/unread-count')
}
