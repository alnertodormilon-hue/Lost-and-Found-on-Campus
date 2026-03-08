import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import App from './App.vue'
import router from './router'
// import './mock'  // 注释掉Mock，使用真实后端

import 'element-plus/dist/index.css'
import 'element-plus/theme-chalk/dark/css-vars.css'
import './styles/index.css'

const app = createApp(App)

// 注册 Element Plus (并配置中文)
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'

app.use(ElementPlus, {
  locale: zhCn,
})

// 注册所有图标
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

const pinia = createPinia()
app.use(pinia)

// 在路由挂载前初始化用户状态（从 localStorage 同步 token）
import { useUserStore } from './store/user'
const userStore = useUserStore(pinia)
userStore.init()

app.use(router)

// 注入全局错误打印以便调试排查白屏问题
const showErrorOnScreen = (msg, stack) => {
  const div = document.createElement('div')
  div.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(255,0,0,0.9);color:white;z-index:99999;padding:20px;font-size:16px;overflow:auto;word-wrap:break-word;'
  div.innerHTML = `<h2>糟糕，页面崩溃了！错误信息：</h2><p><b>${msg}</b></p><pre>${stack || ''}</pre>`
  document.body.appendChild(div)
}

app.config.errorHandler = (err, vm, info) => {
  console.error('Vue errorHandler:', err, info)
  showErrorOnScreen(err.message, err.stack)
}

window.onerror = function (message, source, lineno, colno, error) {
  showErrorOnScreen(message, error ? error.stack : '')
}

window.addEventListener('unhandledrejection', function (event) {
  showErrorOnScreen(event.reason?.message || '未捕获的 Promise 异常', event.reason?.stack)
})

app.mount('#app')
