import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useUserStore = defineStore('user', () => {
  const userInfo = ref(null)
  const token = ref('')

  const isLogin = computed(() => !!token.value)
  const isAdmin = computed(() => userInfo.value?.role === 'admin')
  const unreadCount = computed(() => userInfo.value?.unreadCount || 0)

  const setUserInfo = (data) => {
    userInfo.value = data
    if (data) {
      localStorage.setItem('userInfo', JSON.stringify(data))
    }
  }

  const setToken = (t) => {
    token.value = t
    if (t) {
      localStorage.setItem('token', t)
    } else {
      localStorage.removeItem('token')
      localStorage.removeItem('userInfo')
    }
  }

  const init = () => {
    if (typeof localStorage === 'undefined') return
    
    const storedToken = localStorage.getItem('token')
    if (storedToken) {
      token.value = storedToken
    }
    
    const stored = localStorage.getItem('userInfo')
    if (stored) {
      try {
        userInfo.value = JSON.parse(stored)
      } catch {
        userInfo.value = null
      }
    }
  }

  const logout = () => {
    setToken('')
    userInfo.value = null
  }

  return {
    userInfo,
    token,
    isLogin,
    isAdmin,
    unreadCount,
    setUserInfo,
    setToken,
    init,
    logout,
  }
})
