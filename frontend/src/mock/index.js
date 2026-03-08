import Mock from 'mockjs'

Mock.setup({
  timeout: '300-800',
})

const Random = Mock.Random

// 获取存储的用户数据（延迟执行，避免导入时访问 localStorage）
const getStoredUsers = () => {
  if (typeof localStorage === 'undefined') return []
  try {
    return JSON.parse(localStorage.getItem('registered_users') || '[]')
  } catch {
    return []
  }
}

// 保存用户数据
const saveUsers = (users) => {
  if (typeof localStorage === 'undefined') return
  try {
    localStorage.setItem('registered_users', JSON.stringify(users))
  } catch {}
}

// 注册
Mock.mock('/api/auth/register', 'post', (options) => {
  const data = JSON.parse(options.body)
  const registeredUsers = getStoredUsers()
  
  // 检查用户名是否已存在
  const existUser = registeredUsers.find(u => u.username === data.username)
  if (existUser) {
    return {
      code: 400,
      message: '用户名已存在',
      data: null,
    }
  }
  
  // 验证管理员邀请码
  if (data.role === 'admin' && data.inviteCode !== 'admin123') {
    return {
      code: 400,
      message: '管理员邀请码错误',
      data: null,
    }
  }
  
  // 根据角色设置头像背景色
  const bgColor = data.role === 'admin' ? 'ff6b6b' : 'b6e3f4'
  
  // 创建新用户
  const newUser = {
    id: Random.id(),
    username: data.username,
    nickname: data.nickname,
    password: data.password,
    avatar: `https://api.dicebear.com/7.x/initials/svg?seed=${data.nickname}&backgroundColor=${bgColor}`,
    role: data.role || 'user',
    createdAt: new Date().toISOString(),
  }
  
  registeredUsers.push(newUser)
  saveUsers(registeredUsers)
  
  return {
    code: 200,
    message: '注册成功',
    data: null,
  }
})

// 登录
Mock.mock('/api/auth/login', 'post', (options) => {
  const { username, password, role } = JSON.parse(options.body)
  
  const registeredUsers = getStoredUsers()
  const user = registeredUsers.find(u => u.username === username)
  
  // 如果用户不存在
  if (!user) {
    // 管理员演示账号快速登录（仅用于演示）
    if (role === 'admin' && username === 'admin') {
      return {
        code: 200,
        message: '登录成功',
        data: {
          token: Random.guid(),
          userInfo: {
            id: 'admin_' + Random.id(),
            username: username,
            nickname: '系统管理员',
            avatar: 'https://api.dicebear.com/7.x/initials/svg?seed=Admin&backgroundColor=ff6b6b',
            role: 'admin',
            unreadCount: Random.integer(0, 5),
          },
        },
      }
    }
    return {
      code: 401,
      message: '用户不存在，请先注册',
      data: null,
    }
  }
  
  // 验证密码
  if (user.password !== password) {
    return {
      code: 401,
      message: '密码错误',
      data: null,
    }
  }
  
  // 验证角色权限（如果用户是管理员但尝试以普通用户登录，或反之）
  if (role && user.role !== role) {
    const roleName = user.role === 'admin' ? '管理员' : '普通用户'
    return {
      code: 403,
      message: `该账号是${roleName}，请使用正确的身份登录`,
      data: null,
    }
  }
  
  return {
    code: 200,
    message: '登录成功',
    data: {
      token: Random.guid(),
      userInfo: {
        ...user,
        unreadCount: Random.integer(0, 5),
      },
    },
  }
})

// 验证码
Mock.mock('/api/auth/captcha', 'get', {
  code: 200,
  data: {
    captchaId: Mock.mock('@guid'),
    captchaImage: 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTIwIiBoZWlnaHQ9IjQwIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPjxyZWN0IHdpZHRoPSIxMjAiIGhlaWdodD0iNDAiIGZpbGw9IiNmMGYwZjAiLz48dGV4dCB4PSI2MCIgeT0iMjUiIGZvbnQtc2l6ZT0iMjAiIGZpbGw9IiMzMzMiIHRleHQtYW5jaG9yPSJtaWRkbGUiPjEyMzQ8L3RleHQ+PC9zdmc+',
  },
})

// 发布列表
Mock.mock('/api/posts/search', 'get', (options) => {
  const url = new URL(options.url, 'http://localhost')
  const type = url.searchParams.get('type') || 'all'
  const keyword = url.searchParams.get('keyword') || ''
  const page = parseInt(url.searchParams.get('page')) || 1
  const pageSize = parseInt(url.searchParams.get('pageSize')) || 12

  const list = Mock.mock({
    [`list|${pageSize}`]: [{
      'id|+1': (page - 1) * pageSize + 1,
      title: () => Random.csentence(10, 30),
      type: type === 'all' ? Random.pick(['lost', 'found']) : type,
      category: Random.pick(['校园卡', '手机', '钱包', '钥匙', '电脑', '书籍', '其他']),
      location: Random.pick(['图书馆', '食堂', '教学楼', '宿舍区', '操场', '校门口']),
      'images|0-3': ['https://picsum.photos/300/200?random=' + Random.integer(1, 100)],
      description: () => Random.cparagraph(2, 5),
      contact: Random.cname() + ' ' + Random.string('number', 11),
      status: Random.pick(['pending', 'resolved']),
      createdAt: Random.datetime('yyyy-MM-dd HH:mm'),
      author: {
        id: Random.id(),
        nickname: Random.cname(),
        avatar: 'https://api.dicebear.com/7.x/initials/svg?seed=' + Random.cname(),
      },
    }],
  }).list

  return {
    code: 200,
    data: {
      list: keyword ? list.filter(item => item.title.includes(keyword) || item.description.includes(keyword)) : list,
      total: 100,
      page,
      pageSize,
    },
  }
})

// 发布详情
Mock.mock(/\/api\/posts\/\d+$/, 'get', {
  code: 200,
  data: {
    id: Random.id(),
    title: () => Random.csentence(10, 30),
    type: Random.pick(['lost', 'found']),
    category: Random.pick(['校园卡', '手机', '钱包', '钥匙', '电脑', '书籍', '其他']),
    location: Random.pick(['图书馆', '食堂', '教学楼', '宿舍区', '操场', '校门口']),
    'images|1-5': ['https://picsum.photos/400/300?random=' + Random.integer(1, 100)],
    description: () => Random.cparagraph(3, 8),
    contact: Random.cname() + ' ' + Random.string('number', 11),
    status: Random.pick(['pending', 'resolved']),
    createdAt: Random.datetime('yyyy-MM-dd HH:mm'),
    author: {
      id: Random.id(),
      nickname: Random.cname(),
      avatar: 'https://api.dicebear.com/7.x/initials/svg?seed=' + Random.cname(),
    },
  },
})

// 创建发布
Mock.mock('/api/posts/create', 'post', {
  code: 200,
  message: '发布成功',
  data: {
    id: Random.id(),
  },
})

// 推荐
Mock.mock('/api/posts/recommend', 'get', {
  code: 200,
  data: Mock.mock({
    'list|3-5': [{
      'id|+1': 1,
      title: () => Random.csentence(10, 20),
      type: Random.pick(['lost', 'found']),
      category: Random.pick(['校园卡', '手机', '钱包', '钥匙', '电脑']),
      location: Random.pick(['图书馆', '食堂', '教学楼', '宿舍区']),
      'matchScore|60-99': 1,
      createdAt: Random.datetime('yyyy-MM-dd HH:mm'),
    }],
  }).list,
})

// 最新成功寻回案例
Mock.mock('/api/posts/success-cases', 'get', {
  code: 200,
  data: Mock.mock({
    'list|8': [{
      'id|+1': 1,
      title: () => Random.csentence(8, 16),
      type: Random.pick(['lost', 'found']),
      category: Random.pick(['校园卡', '手机', '钱包', '钥匙', '电脑']),
      resolver: Random.cname(),
      resolvedAt: Random.datetime('yyyy-MM-dd HH:mm'),
    }],
  }).list,
})

// OCR识别
Mock.mock('/api/ai/ocr-recognize', 'post', {
  code: 200,
  data: {
    name: Random.pick(['学生卡', '身份证', 'iPhone手机', '黑色钱包']),
    description: () => Random.cparagraph(1, 3),
    location: Random.pick(['图书馆一楼', '食堂二楼', '教学楼A座']),
  },
})

// 我的发布
Mock.mock('/api/user/my-posts', 'get', (options) => {
  const url = new URL(options.url, 'http://localhost')
  const page = parseInt(url.searchParams.get('page')) || 1
  const pageSize = parseInt(url.searchParams.get('pageSize')) || 10

  return {
    code: 200,
    data: Mock.mock({
      [`list|${pageSize}`]: [{
        'id|+1': (page - 1) * pageSize + 1,
        title: () => Random.csentence(10, 30),
        type: Random.pick(['lost', 'found']),
        category: Random.pick(['校园卡', '手机', '钱包', '钥匙', '电脑', '书籍']),
        'images|0-2': ['https://picsum.photos/200/150?random=' + Random.integer(1, 100)],
        status: Random.pick(['pending', 'resolved']),
        createdAt: Random.datetime('yyyy-MM-dd HH:mm'),
      }],
      total: 50,
      page,
      pageSize,
    }),
  }
})

// 删除
Mock.mock(/\/api\/user\/my-posts\/\d+$/, 'delete', {
  code: 200,
  message: '删除成功',
  data: null,
})

// 通知
Mock.mock('/api/user/notifications', 'get', {
  code: 200,
  data: Mock.mock({
    'list|5-10': [{
      'id|+1': 1,
      'type|1': ['match', 'system', 'audit'],
      title: () => Random.csentence(5, 15),
      content: () => Random.cparagraph(1, 2),
      isRead: false,
      createdAt: Random.datetime('yyyy-MM-dd HH:mm'),
    }],
  }).list,
})

// 标记已读
Mock.mock('/api/user/notifications/read', 'post', {
  code: 200,
  message: '操作成功',
  data: null,
})

// 管理员统计
Mock.mock('/api/admin/statistics', 'get', {
  code: 200,
  data: {
    overview: {
      totalLost: 156,
      totalFound: 142,
      resolvedCount: 98,
      pendingCount: 200,
      resolveRate: 32.9,
    },
    trend: Mock.mock({
      'dates|7': ['@date("MM-dd")'],
      'lost|7': ['@integer(5, 30)'],
      'found|7': ['@integer(5, 25)'],
    }),
    categoryStats: Mock.mock({
      'list|6': [{
        'name|+1': ['校园卡', '手机', '钱包', '钥匙', '电脑', '其他'],
        'value|10-50': 1,
      }],
    }).list,
  },
})

// 管理员删除物品
Mock.mock(/\/api\/admin\/items\/\d+$/, 'delete', {
  code: 200,
  message: '删除成功',
  data: null,
})

// 管理员物品列表
Mock.mock('/api/admin/items', 'get', (options) => {
  const url = new URL(options.url, 'http://localhost')
  const page = parseInt(url.searchParams.get('page')) || 1
  const pageSize = parseInt(url.searchParams.get('pageSize')) || 10

  return {
    code: 200,
    data: Mock.mock({
      [`list|${pageSize}`]: [{
        'id|+1': (page - 1) * pageSize + 1,
        title: () => Random.csentence(10, 30),
        type: Random.pick(['lost', 'found']),
        category: Random.pick(['校园卡', '手机', '钱包', '钥匙', '电脑', '书籍']),
        author: Random.cname(),
        status: Random.pick(['pending', 'resolved', 'rejected']),
        createdAt: Random.datetime('yyyy-MM-dd HH:mm'),
      }],
      total: 100,
      page,
      pageSize,
    }),
  }
})

export default Mock
