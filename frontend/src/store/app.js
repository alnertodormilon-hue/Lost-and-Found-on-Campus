import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  const isDark = ref(false)
  const sidebarCollapsed = ref(false)

  const toggleTheme = () => {
    isDark.value = !isDark.value
    if (typeof localStorage !== 'undefined') {
      localStorage.setItem('theme', isDark.value ? 'dark' : 'light')
    }
    if (isDark.value) {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
  }

  const toggleSidebar = () => {
    sidebarCollapsed.value = !sidebarCollapsed.value
  }

  const initTheme = () => {
    if (typeof localStorage === 'undefined') return
    
    const stored = localStorage.getItem('theme')
    if (stored === 'dark') {
      isDark.value = true
      document.documentElement.classList.add('dark')
    }
  }

  return {
    isDark,
    sidebarCollapsed,
    toggleTheme,
    toggleSidebar,
    initTheme,
  }
})
