import { createRouter, createWebHashHistory } from 'vue-router'
import { useUserStore } from '@/store/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/auth/login.vue'),
    meta: { public: true },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/auth/register.vue'),
    meta: { public: true },
  },
  {
    path: '/',
    name: 'Layout',
    component: () => import('@/components/Layout.vue'),
    redirect: '/home',
    children: [
      {
        path: '/home',
        name: 'Home',
        component: () => import('@/views/home/index.vue'),
        meta: { title: '首页' },
      },
      {
        path: '/lobby',
        name: 'Lobby',
        component: () => import('@/views/lobby/index.vue'),
        meta: { title: '大厅' },
      },
      {
        path: '/post/:type?',
        name: 'Post',
        component: () => import('@/views/post/index.vue'),
        meta: { title: '发布信息' },
      },
      {
        path: '/detail/:id',
        name: 'Detail',
        component: () => import('@/views/home/detail.vue'),
        meta: { title: '详情' },
      },
      {
        path: '/profile',
        name: 'Profile',
        component: () => import('@/views/user/profile.vue'),
        meta: { title: '个人中心' },
      },
      {
        path: '/my-posts',
        name: 'MyPosts',
        component: () => import('@/views/user/my-posts.vue'),
        meta: { title: '我的发布' },
      },
      {
        path: '/notifications',
        name: 'Notifications',
        component: () => import('@/views/user/notifications.vue'),
        meta: { title: '消息通知' },
      },
      {
        path: '/messages',
        name: 'Messages',
        component: () => import('@/views/user/messages.vue'),
        meta: { title: '我的私信' },
      },
    ],
  },
  {
    path: '/admin',
    name: 'Admin',
    component: () => import('@/views/admin/layout.vue'),
    redirect: '/admin/dashboard',
    meta: { requiresAdmin: true },
    children: [
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: () => import('@/views/admin/dashboard.vue'),
        meta: { title: '数据看板' },
      },
      {
        path: 'items',
        name: 'AdminItems',
        component: () => import('@/views/admin/items.vue'),
        meta: { title: '物品管理' },
      },
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('@/views/admin/users.vue'),
        meta: { title: '用户管理' },
      },
      {
        path: 'records',
        name: 'AdminRecords',
        component: () => import('@/views/admin/records.vue'),
        meta: { title: '找回记录' },
      },
    ],
  },
  {
    path: '/403',
    name: 'Forbidden',
    component: () => import('@/views/error/403.vue'),
    meta: { public: true },
  },
  {
    path: '/404',
    name: 'NotFound',
    component: () => import('@/views/error/404.vue'),
    meta: { public: true },
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/404',
  },
]

const router = createRouter({
  history: createWebHashHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  },
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()

  // 未登录且访问非公开页面，跳转到登录
  if (!userStore.isLogin && !to.meta.public) {
    next('/login')
    return
  }

  // 已登录且访问登录页，跳转到首页
  if (userStore.isLogin && to.path === '/login') {
    next('/home')
    return
  }

  // 非管理员访问管理后台
  if (to.meta.requiresAdmin && !userStore.isAdmin) {
    next('/403')
    return
  }

  next()
})

export default router
