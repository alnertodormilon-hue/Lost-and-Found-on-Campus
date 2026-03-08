<template>
  <div class="post-page-modern">
    <!-- 沉浸式头部区域 -->
    <div class="hero-header" :class="postType">
      
      <!-- 动态流光与呼吸晕环效果 -->
      <!-- 动态流光与呼吸晕环效果 -->
      <div class="hero-bg-shapes">
        <div class="shape shape-1"></div>
        <div class="shape shape-2"></div>
        <div class="shape shape-3"></div>
        <div class="shape shape-4"></div>
      </div>
      
      <!-- 悬浮玻璃态几何装饰物 (左侧) -->
      <div class="hero-decor left-decor">
        <div class="glass-element glass-circle"></div>
        <div class="glass-element glass-capsule"></div>
      </div>
      
      <!-- 悬浮玻璃态几何装饰物 (右侧) -->
      <div class="hero-decor right-decor">
        <div class="glass-element glass-card">
          <div class="mini-line"></div>
          <div class="mini-line short"></div>
        </div>
        <div class="glass-element glass-ring"></div>
      </div>

      <div class="hero-content">
        <div class="hero-icon-box">
          <el-icon v-if="isLost"><ShoppingBag /></el-icon>
          <el-icon v-else><Present /></el-icon>
        </div>
        <h1 class="hero-title">{{ pageTitle }}</h1>
        <p class="hero-subtitle">{{ pageDesc }}</p>
      </div>
    </div>

    <!-- 三列平铺主内容区 -->
    <div class="main-container layout-three-col">
      
      <!-- 第一列：上传图片 -->
      <div class="column-wrapper">
        <div class="column-banner" :class="{ active: currentStep >= 1, completed: currentStep > 1 }">
          <div class="banner-icon">
            <el-icon v-if="currentStep > 1"><Check /></el-icon><span v-else>1</span>
          </div>
          <span class="banner-text">上传图片</span>
        </div>

        <div class="content-card flex-col-card upload-card" :class="{ 'has-content': form.images.length > 0 }">
          <div class="card-header">
            <div class="title-with-icon">
              <el-icon class="title-icon"><PictureFilled /></el-icon>
              <h2>物品图片</h2>
            </div>
            <div class="ai-badge">
              <span class="sparkle">✨</span> AI 智能识别已开启
            </div>
          </div>

          <div class="upload-area-modern flex-1-area" 
               :class="{ 'is-dragover': isDragover, 'is-scanning': isScanning }"
               @click="triggerUpload"
               @dragover.prevent="isDragover = true"
               @dragleave.prevent="isDragover = false"
               @drop.prevent="handleDrop">
            
            <input 
              ref="fileInput"
              type="file" 
              accept="image/*" 
              multiple 
              class="hidden-input"
              @change="handleFileChange"
            >
            
            <!-- 初始化空状态提示 -->
            <template v-if="form.images.length === 0">
              <div class="upload-empty-state">
                <div class="icon-circle">
                  <el-icon><UploadFilled /></el-icon>
                </div>
                <h3>点击或将图片拖拽到这里</h3>
                <p>支持 JPG, PNG 格式，最多上传 5 张</p>
              </div>
            </template>
            
            <!-- 选中图片后的独立预览网格区 -->
            <template v-else>
              <div class="preview-grid" @click.stop>
                <div v-for="(img, index) in form.images" :key="index" class="preview-box">
                  <el-image :src="img.url" fit="cover" class="preview-img" />
                  <div class="delete-overlay" @click="removeImage(index)">
                    <el-icon><Delete /></el-icon>
                  </div>
                </div>
                <div v-if="form.images.length < 5" class="add-more-box" @click="triggerUpload">
                  <el-icon><Plus /></el-icon>
                  <span>继续添加</span>
                </div>
              </div>
            </template>

            <!-- 科技感的 AI 扫描动画层 -->
            <div class="ai-scan-overlay" v-if="isScanning">
              <div class="scanner-laser"></div>
              <div class="scanner-content">
                <div class="spinner"></div>
                <p>AI 视觉引擎正在解析物品特征...</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 第二列：完善信息 -->
      <div class="column-wrapper middle-column">
        <div class="column-banner" :class="{ active: currentStep >= 2, completed: currentStep > 2 }">
          <div class="banner-icon">
            <el-icon v-if="currentStep > 2"><Check /></el-icon><span v-else>2</span>
          </div>
          <span class="banner-text">完善信息</span>
        </div>

        <div class="content-card flex-col-card form-card" :class="{ 'unlocked': currentStep >= 2 }">
          <div class="card-header" style="margin-bottom: 16px;">
            <div class="title-with-icon">
              <el-icon class="title-icon"><Document /></el-icon>
              <h2>详细信息</h2>
            </div>
          </div>
          
          <!-- 表单遮罩层（如果还未上传图片则半透明且禁用指示） -->
          <div class="form-lock-mask" v-if="currentStep < 2">
            <p>请先上传物品图片</p>
          </div>

          <el-form
            ref="formRef"
            :model="form"
            :rules="rules"
            label-position="top"
            class="modern-form flex-1-area"
            :disabled="currentStep < 2"
          >
            <!-- 引入 el-row 分组显示以压缩垂直高度 -->
            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="物品名称" prop="title">
                  <div class="input-wrapper" :class="{ 'is-ai-filled': aiFields.includes('title') }">
                    <el-input v-model="form.title" placeholder="例如：校园卡、深色长柄雨伞" size="large" />
                    <el-tooltip content="由 AI 自动填充" placement="top" v-if="aiFields.includes('title')">
                      <el-icon class="ai-hint-icon"><MagicStick /></el-icon>
                    </el-tooltip>
                  </div>
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="物品分类" prop="category">
                  <el-select v-model="form.category" placeholder="请选择物品分类" size="large" class="full-width-select" style="width: 100%;">
                    <el-option label="校园卡/证件" value="校园卡" />
                    <el-option label="数码产品" value="数码产品" />
                    <el-option label="钱包/现金" value="钱包" />
                    <el-option label="钥匙" value="钥匙" />
                    <el-option label="书籍/文具" value="书籍" />
                    <el-option label="日用品/伞" value="日用品" />
                    <el-option label="其他" value="其他" />
                  </el-select>
                </el-form-item>
              </el-col>
            </el-row>

            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item :label="isLost ? '大概丢失位置' : '拾得位置'" prop="location">
                  <div class="input-wrapper" :class="{ 'is-ai-filled': aiFields.includes('location') }">
                    <el-input v-model="form.location" placeholder="例如：一食堂二楼" size="large">
                    </el-input>
                    <el-tooltip content="由 AI 自动推断" placement="top" v-if="aiFields.includes('location')">
                      <el-icon class="ai-hint-icon"><MagicStick /></el-icon>
                    </el-tooltip>
                  </div>
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item :label="isLost ? '发现丢失的时间' : '拾取的时间'" prop="date">
                  <el-date-picker
                    v-model="form.date"
                    type="datetime"
                    placeholder="选择日期和时间"
                    size="large"
                    class="full-width-picker"
                    format="YYYY-MM-DD HH:mm"
                    style="width: 100%;"
                  />
                </el-form-item>
              </el-col>
            </el-row>

            <el-row :gutter="20">
              <el-col :span="24">
                <el-form-item label="外观补充描述" prop="description">
                  <div class="textarea-wrapper" :class="{ 'is-ai-filled': aiFields.includes('description') }">
                    <el-input
                      v-model="form.description"
                      type="textarea"
                      :rows="2"
                      placeholder="补充描述物品的特征、颜色..."
                      maxlength="500"
                      resize="none"
                    />
                    <el-tooltip content="基于图片 AI 生成的描述" placement="top" v-if="aiFields.includes('description')">
                      <div class="ai-badge-corner" style="top: 8px; right: 8px;">
                        <el-icon><MagicStick /></el-icon> AI 辅助填写
                      </div>
                    </el-tooltip>
                  </div>
                </el-form-item>
              </el-col>
            </el-row>

              <el-row :gutter="20">
                <el-col :span="24">
                  <el-form-item label="您的联系方式" prop="contact" style="margin-bottom: 0;">
                    <el-input
                      v-model="form.contact"
                      placeholder="请输入手机号或微信号，设置隐私可见"
                      size="large"
                    >
                      <template #prefix><el-icon><Iphone /></el-icon></template>
                    </el-input>
                  </el-form-item>
                </el-col>
              </el-row>

              <!-- 手动触发 AI 识别按钮 -->
              <div class="ai-trigger-area" v-if="form.images.length > 0">
                <el-button 
                  type="success" 
                  plain 
                  class="full-width mt-4" 
                  @click="triggerManualOCR" 
                  :loading="isScanning"
                  round
                >
                  <el-icon><MagicStick /></el-icon>
                  {{ isScanning ? '正在分析图片并提取物品特征...' : '一键 AI 智能提取并填充表单' }}
                </el-button>
              </div>
            </el-form>
          </div>
        </div>

      <!-- 第三列：确认发布 -->
      <div class="column-wrapper">
        <div class="column-banner" :class="{ active: currentStep >= 3 }">
          <div class="banner-icon"><span>3</span></div>
          <span class="banner-text">确认操作</span>
        </div>

        <div class="content-card flex-col-card action-card">
          <div class="confirm-status-area">
             <div class="status-icon-wrapper" :class="{ 'ready': currentStep >= 2 }">
               <el-icon v-if="currentStep >= 2"><Position /></el-icon>
               <el-icon v-else><Lock /></el-icon>
             </div>
             <h3>{{ currentStep < 2 ? '等待完善信息' : '一切就绪' }}</h3>
             <p>{{ currentStep < 2 ? '请按照左侧步骤完成图片上传及信息填写，即可解锁发布操作。' : '请仔细核对前两步的信息无误后，点击下方按钮完成发布此启事。' }}</p>
          </div>

          <!-- 加急开关区域 -->
          <div class="urgent-switch-wrapper" v-if="isLost">
            <el-switch
              v-model="form.isUrgent"
              :active-value="1"
              :inactive-value="0"
              style="--el-switch-on-color: #EF4444;"
              active-text="🚨 标记为加急寻物（将在首页高亮展示）"
            />
          </div>

          <div class="vertical-actions">
            <el-button 
              type="primary" 
              size="large" 
              class="submit-btn full-width" 
              :class="postType"
              :loading="submitting"
              :disabled="currentStep < 2"
              @click="handleSubmit"
              round
            >
              {{ submitting ? '正在处理发布请求...' : '确认发布' }}
            </el-button>
            <el-button size="large" class="cancel-btn full-width" @click="$router.back()" round>放弃编辑返回</el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { 
  Plus, Check, Delete, UploadFilled, PictureFilled, 
  Document, MagicStick, LocationInformation, Iphone, Position, ShoppingBag, Present, Lock
} from '@element-plus/icons-vue'
import { createPost, ocrRecognize, uploadImage } from '@/api/post'
import { compressImage, getLocation } from '@/utils/common'

const route = useRoute()
const router = useRouter()
const formRef = ref(null)
const fileInput = ref(null)

const submitting = ref(false)
const isScanning = ref(false)
const isDragover = ref(false)
const aiFields = ref([])
const currentStep = ref(1) // 1: 上传图片, 2: 表单, 3: 提交中

// 路由与文案计算
const isLost = computed(() => route.params.type === 'lost')
const postType = computed(() => route.params.type || 'lost') // 'lost' 或 'found'
const pageTitle = computed(() => isLost.value ? '发布寻物启事' : '发布招领启事')
const pageDesc = computed(() => 
  isLost.value 
    ? '提供详细特征和图片，让拾主能够迅速定位您的物品' 
    : '上传物品照片，AI 将协助您快速提取特征并通知失主'
)

// 数据表单
const form = reactive({
  type: route.params.type || 'lost',
  title: '',
  category: '',
  location: '',
  date: new Date(),
  description: '',
  contact: '',
  images: [],
  isUrgent: 0,
})

const rules = {
  title: [{ required: true, message: '请输入物品名称', trigger: 'blur' }],
  category: [{ required: true, message: '请选择分类', trigger: 'change' }],
  location: [{ required: true, message: '请输入位置', trigger: 'blur' }],
  date: [{ required: true, message: '请选择时间', trigger: 'change' }],
  description: [{ required: true, message: '请输入补充描述', trigger: 'blur' }],
  contact: [{ required: true, message: '请输入联系方式以便沟通', trigger: 'blur' }],
}

// 图片输入触发
const triggerUpload = () => {
  fileInput.value?.click()
}

// 处理拖拽逻辑
const handleDrop = (e) => {
  isDragover.value = false
  const files = e.dataTransfer.files
  processFiles(Array.from(files))
}

const handleFileChange = (e) => {
  const files = Array.from(e.target.files)
  processFiles(files)
  // 清空 value 确保下次选同一张图能触发 change
  e.target.value = ''
}

const processFiles = async (files) => {
  if (files.length === 0) return
  
  // 过滤非图片
  const imageFiles = files.filter(f => f.type.startsWith('image/'))
  if (imageFiles.length === 0) {
    ElMessage.warning('请上传图片文件')
    return
  }

  const isFirstUpload = form.images.length === 0

  for (const file of imageFiles) {
    if (form.images.length >= 5) {
      ElMessage.warning('最多只能上传 5 张图片')
      break
    }
    
    try {
      const compressed = await compressImage(file)
      const url = URL.createObjectURL(compressed)
      form.images.push({ file: compressed, url })
    } catch (error) {
      ElMessage.error('图片压缩处理失败')
    }
  }
  
  if(form.images.length > 0 && currentStep.value < 2) {
    currentStep.value = 2 // 开启第二步表单
  }
}

// 模拟 AI 识别流程并高亮字段
const performOCR = async (file) => {
  isScanning.value = true
  aiFields.value = []
  
  try {
    // 强制至少显示一段动画时间提升感知
    await new Promise(resolve => setTimeout(resolve, 2000))
    const res = await ocrRecognize(file)
    
    // 注入解析结果
    if (res.name) {
      form.title = res.name
      aiFields.value.push('title')
    }
    if (res.description) {
      form.description = res.description
      aiFields.value.push('description')
    }
    if (res.location) {
      form.location = res.location
      aiFields.value.push('location')
    }
    
    ElMessage({
      message: '✨ AI 已为您提取物品特征并填充',
      type: 'success',
      customClass: 'modern-toast'
    })
  } catch (error) {
    // 静默失败，不打断体验
    console.warn('AI识别未提取到有效数据')
    ElMessage.warning('未能识别出清晰特征，请尝试补充局部细节或手动填写')
  } finally {
    isScanning.value = false
  }
}

// 用户手动点击进行 AI 识别
const triggerManualOCR = () => {
  if (form.images.length === 0) {
    ElMessage.warning('请先至少上传一张物品图片！')
    return
  }
  // 取出压缩好的 file 去识别（这里简单取第一张或最清晰的一张）
  const firstImageFile = form.images[0].file
  if (firstImageFile) {
    performOCR(firstImageFile)
  }
}

const removeImage = (index) => {
  URL.revokeObjectURL(form.images[index].url)
  form.images.splice(index, 1)
  if (form.images.length === 0) {
    currentStep.value = 1 // 退回第一步
  }
}

const getCurrentLocation = async () => {
  try {
    const loc = await getLocation()
    // 之前 loc 是一个对象 {lat: xx, lng: xx}，直接赋值给字符串会导致显示 [object Object]
    // 这里做文字占位替代，或者拼接成经纬度字符串
    form.location = '当前位置（已获取）'
    ElMessage.success('定位获取成功')
  } catch (error) {
    ElMessage.warning('定位失败，请允许权限或手动输入')
  }
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) {
    ElMessage.warning('请完善表单必填信息')
    return
  }

  submitting.value = true
  currentStep.value = 3
  
  try {
    const imageUrls = []
    // 执行照片并行上传
    const uploadPromises = form.images.map(img => {
      if (img.file) return uploadImage(img.file)
      return Promise.resolve({ url: img.url }) // 处理本来是网络图片的情况 (尽管当前逻辑全是文件)
    })
    
    const results = await Promise.all(uploadPromises)
    imageUrls.push(...results.map(r => r.url))

    // 提交数据字典
    await createPost({ ...form, images: imageUrls.join(',') })
    
    ElMessage.success({ message: '发布成功！', center: true })
    router.push('/home')
  } catch (error) {
    ElMessage.error('发布失败，请稍后重试')
    currentStep.value = 2 // 回退步骤
  } finally {
    submitting.value = false
  }
}

onMounted(() => {
  if (route.params.type) {
    form.type = route.params.type
  }
})
</script>

<style scoped>
/* 全局变量 */
.post-page-modern {
  --primary-color: #2563EB;
  --lost-color: #EF4444; 
  --lost-light: #FEF2F2;
  --found-color: #10B981;
  --found-light: #ECFDF5;
  --bg-color: #F8FAFC;
  --card-bg: #FFFFFF;
  --text-main: #1E293B;
  --text-regular: #475569;
  --text-light: #94A3B8;
  --border-radius: 20px;
  
  min-height: 100vh;
  background-color: var(--bg-color);
  padding-bottom: 80px;
}

/* ================= 沉浸式头部区域 ================= */
.hero-header {
  position: relative;
  padding: 60px 20px 100px;
  text-align: center;
  color: white;
  margin-bottom: -40px; /* 让内容卡片网上叠拼 */
  border-radius: 36px;
  margin: 16px 16px -40px 16px; /* 叠加悬浮margin */
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
}

.hero-header.lost { background: linear-gradient(135deg, #F87171 0%, #EF4444 100%); }
.hero-header.found { background: linear-gradient(135deg, #34D399 0%, #10B981 100%); }

/* 背景斑斓光效 */
.hero-bg-shapes {
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0.8;
  overflow: hidden;
  border-radius: 36px;
}
.shape {
  position: absolute;
  border-radius: 50%;
  filter: blur(60px);
  animation: float-blob 10s infinite alternate cubic-bezier(0.45, 0, 0.55, 1);
}

@keyframes float-blob {
  0% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(30px, -30px) scale(1.1); }
  100% { transform: translate(-30px, 30px) scale(0.9); }
}

.hero-header.lost .shape-1 { width: 300px; height: 300px; background: rgba(254, 202, 202, 0.4); top: -50px; left: -50px; }
.hero-header.lost .shape-2 { width: 400px; height: 400px; background: rgba(185, 28, 28, 0.3); bottom: -100px; right: 10%; animation-delay: -3s; }
.hero-header.lost .shape-3 { width: 250px; height: 250px; background: rgba(253, 164, 175, 0.4); top: 20%; left: 30%; animation-delay: -7s; }
.hero-header.lost .shape-4 { width: 350px; height: 350px; background: rgba(254, 226, 226, 0.2); bottom: 10%; right: 40%; animation-delay: -2s; }

.hero-header.found .shape-1 { width: 300px; height: 300px; background: rgba(167, 243, 208, 0.4); top: -50px; left: -50px; }
.hero-header.found .shape-2 { width: 400px; height: 400px; background: rgba(4, 120, 87, 0.3); bottom: -100px; right: 10%; animation-delay: -3s; }
.hero-header.found .shape-3 { width: 250px; height: 250px; background: rgba(110, 231, 183, 0.4); top: 20%; left: 30%; animation-delay: -7s; }
.hero-header.found .shape-4 { width: 350px; height: 350px; background: rgba(209, 250, 229, 0.2); bottom: 10%; right: 40%; animation-delay: -2s; }

/* 悬浮玻璃装饰部件 */
.hero-decor {
  position: absolute;
  top: 0;
  bottom: 0;
  width: 300px;
  pointer-events: none;
  z-index: 5;
}
.left-decor { left: 0; }
.right-decor { right: 0; }

.glass-element {
  position: absolute;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.25), rgba(255, 255, 255, 0.05));
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.4);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  animation: float-obj 6s infinite ease-in-out alternate;
}

@keyframes float-obj {
  0% { transform: translateY(0) rotate(var(--rot, 0deg)); }
  100% { transform: translateY(-20px) rotate(var(--rot, 0deg)); }
}

.glass-circle {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  top: 15%;
  left: 25%;
  animation-delay: -1s;
}
.glass-capsule {
  width: 140px;
  height: 48px;
  border-radius: 24px;
  bottom: 30%;
  left: 45%;
  --rot: -20deg;
  animation-duration: 8s;
}
.glass-card {
  width: 120px;
  height: 140px;
  border-radius: 20px;
  top: 10%;
  right: 25%;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  --rot: 15deg;
  animation-delay: -0.5s;
}
.mini-line {
  height: 10px;
  background: rgba(255, 255, 255, 0.5);
  border-radius: 5px;
  width: 100%;
}
.mini-line.short { width: 60%; }

.ai-trigger-area {
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px dashed #E5E7EB;
}

.glass-ring {
  width: 110px;
  height: 110px;
  border-radius: 50%;
  border: 10px solid rgba(255, 255, 255, 0.25);
  background: transparent;
  backdrop-filter: none;
  box-shadow: none;
  bottom: 25%;
  right: 45%;
  --rot: 5deg;
  animation-duration: 7s;
}

.hero-content {
  position: relative;
  z-index: 10;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.hero-icon-box {
  width: 64px;
  height: 64px;
  background: rgba(255, 255, 255, 0.2);
  backdrop-filter: blur(8px);
  border-radius: 20px;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 32px;
  margin-bottom: 16px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.hero-title {
  font-size: 32px;
  font-weight: 800;
  margin-bottom: 8px;
  letter-spacing: -0.5px;
}

.hero-subtitle {
  font-size: 16px;
  opacity: 0.9;
  max-width: 500px;
}

/* ================= 三列平铺主内容区 ================= */
.layout-three-col {
  max-width: 1600px;
  margin: 0 auto;
  padding: 0 20px 80px;
  display: flex;
  align-items: stretch; /* 强制等高 */
  gap: 24px;
  position: relative;
  z-index: 10;
  margin-top: -60px; /* 沉浸式向上层叠重叠在头部背景上 */
}

.column-wrapper {
  flex: 1; /* 两侧列等宽平分空间 */
  min-width: 260px; /* 最小保证不能被无限挤压 */
  display: flex;
  flex-direction: column;
}
.column-wrapper.middle-column {
  flex: 1.35; /* 中间列占据稍大的比例即可，不需要太大 */
  min-width: 320px;
}

/* 顶部放大横幅 */
.column-banner {
  background: white;
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  box-shadow: 0 10px 30px -5px rgba(0,0,0,0.08);
  transition: all 0.3s;
}
.column-banner.active {
  box-shadow: 0 15px 35px -5px rgba(0,0,0,0.12);
}

.banner-icon {
  width: 36px;
  height: 36px;
  background: var(--bg-color);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  font-weight: bold;
  color: var(--text-light);
  transition: all 0.3s;
}
.column-banner.active .banner-icon {
  background: var(--primary-color);
  color: white;
  box-shadow: 0 4px 12px rgba(37,99,235,0.3);
}
.column-banner.completed .banner-icon {
  background: var(--found-color); /* 绿色对勾 */
}

.banner-text {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-light); /* 未激活的灰色文本 */
  transition: all 0.3s;
}
.column-banner.active .banner-text {
  color: var(--text-main);
}

.content-card {
  background: var(--card-bg);
  border-radius: var(--border-radius);
  padding: 32px 24px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.03);
  border: 1px solid rgba(0,0,0,0.02);
  transition: box-shadow 0.3s;
  flex: 1; /* 让内部卡片填满所在列的剩余高度，实现真正的等高 */
}
.flex-col-card {
  display: flex;
  flex-direction: column;
}
.flex-1-area {
  display: flex;
  flex-direction: column;
  flex: 1; /* 让内容区域能随卡片拉伸填满内部 */
}
.content-card:hover {
  box-shadow: 0 10px 30px rgba(0,0,0,0.06);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  flex-wrap: wrap;
  gap: 12px;
}
.title-with-icon {
  display: flex;
  align-items: center;
  gap: 12px;
}
.title-icon {
  font-size: 24px;
  color: var(--primary-color);
  background: var(--primary-light);
  padding: 8px;
  border-radius: 12px;
}
.card-header h2 {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-main);
  white-space: nowrap;
}
.ai-badge {
  font-size: 13px;
  font-weight: 600;
  color: #8B5CF6;
  background: #EDE9FE;
  padding: 6px 12px;
  border-radius: 20px;
  display: flex;
  align-items: center;
  gap: 4px;
}
.sparkle { animation: pulse 2s infinite; }
@keyframes pulse { 0%, 100% { opacity: 1; transform: scale(1); } 50% { opacity: 0.6; transform: scale(1.1); } }

/* ================= 智能图片上传区域 ================= */
.upload-area-modern {
  position: relative;
  min-height: 240px;
  border: 2px dashed #CBD5E1;
  border-radius: 16px;
  background: #F8FAFC;
  transition: all 0.3s;
  cursor: pointer;
  overflow: hidden;
}
.upload-card.has-content .upload-area-modern {
  border-style: solid;
  border-color: transparent;
  background: transparent;
}
.upload-area-modern.is-dragover {
  border-color: var(--primary-color);
  background: var(--primary-light);
  transform: scale(1.01);
}

.hidden-input { display: none; }

.upload-empty-state {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  height: 240px;
  color: var(--text-regular);
}
.icon-circle {
  width: 64px;
  height: 64px;
  background: white;
  border-radius: 50%;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 32px;
  color: var(--primary-color);
  box-shadow: 0 4px 12px rgba(0,0,0,0.05);
  margin-bottom: 16px;
  transition: transform 0.3s;
}
.upload-area-modern:hover .icon-circle { transform: translateY(-5px); }
.upload-empty-state h3 { font-size: 18px; font-weight: 600; margin-bottom: 8px; color: var(--text-main); }
.upload-empty-state p { font-size: 13px; color: var(--text-light); }

/* 图片预览网格 */
.preview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
  gap: 16px;
  padding: 4px;
}
.preview-box {
  width: 100%;
  aspect-ratio: 1;
  border-radius: 16px;
  overflow: hidden;
  position: relative;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}
.preview-img { width: 100%; height: 100%; transition: transform 0.3s; }
.preview-box:hover .preview-img { transform: scale(1.05); }

.delete-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 32px;
  color: white;
  opacity: 0;
  transition: opacity 0.2s;
  cursor: pointer;
}
.preview-box:hover .delete-overlay { opacity: 1; }

.add-more-box {
  width: 100%;
  aspect-ratio: 1;
  border-radius: 16px;
  border: 2px dashed #E2E8F0;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  color: var(--text-light);
  font-size: 32px;
  transition: all 0.3s;
  background: white;
}
.add-more-box:hover {
  border-color: var(--primary-color);
  color: var(--primary-color);
  background: var(--primary-light);
}
.add-more-box span { font-size: 14px; margin-top: 8px; font-weight: 500; }

/* AI 科技扫描动画层 (仿激光仪) */
.ai-scan-overlay {
  position: absolute;
  inset: 0;
  background: rgba(15, 23, 42, 0.75); /* 深色磨砂背景突显激光 */
  backdrop-filter: blur(4px);
  z-index: 100;
  display: flex;
  justify-content: center;
  align-items: center;
  border-radius: 16px;
  overflow: hidden;
}
.scanner-laser {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 4px;
  background: #8B5CF6;
  box-shadow: 0 0 20px 5px rgba(139, 92, 246, 0.8);
  animation: laserScan 1.5s ease-in-out infinite alternate;
}
@keyframes laserScan { 0% { top: 0; } 100% { top: 100%; } }

.scanner-content {
  text-align: center;
  color: white;
  z-index: 2;
}
.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid rgba(139, 92, 246, 0.3);
  border-top-color: #8B5CF6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 16px;
}
@keyframes spin { to { transform: rotate(360deg); } }
.scanner-content p { font-size: 15px; font-weight: 600; letter-spacing: 1px; }

/* ================= 现代化表单区域 (Apple 结构风格) ================= */
.form-card {
  position: relative;
  transition: opacity 0.3s, filter 0.3s;
}
.form-lock-mask {
  position: absolute;
  inset: 0;
  background: rgba(255,255,255,0.7);
  backdrop-filter: blur(2px);
  z-index: 50;
  display: flex;
  justify-content: center;
  align-items: center;
  border-radius: var(--border-radius);
}
.form-lock-mask p {
  background: white;
  padding: 12px 24px;
  border-radius: 20px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  font-weight: 600;
  color: var(--text-main);
}

.modern-form .form-row {
  display: flex;
  gap: 24px;
}
.modern-form .flex-1 { flex: 1; }

.modern-form :deep(.el-form-item__label) {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-main);
  padding-bottom: 8px;
}

/* 输入框重置与基础样式 */
.input-wrapper, .textarea-wrapper { 
  position: relative; 
  width: 100%;
}
.modern-form :deep(.el-input), .modern-form :deep(.el-textarea), .modern-form :deep(.el-select), .modern-form :deep(.el-date-editor) {
  width: 100%;
}
.modern-form :deep(.el-input__wrapper), 
.modern-form :deep(.el-textarea__inner), 
.modern-form :deep(.el-select__wrapper),
.modern-form :deep(.el-date-editor) {
  background: #F4F0FF;
  box-shadow: 0 0 0 1px #E9D5FF;
  border-radius: 12px;
  padding: 12px 16px;
  border: 1px solid transparent;
  transition: all 0.3s;
  width: 100%;
  height: 52px;
  min-height: 52px;
  display: flex;
  align-items: center;
}
.modern-form :deep(.el-date-editor .el-input__wrapper),
.modern-form :deep(.el-select__wrapper) {
  background: transparent !important;
  box-shadow: none !important;
  border: none !important;
  height: 100%;
  padding: 0;
  display: flex;
  align-items: center;
}
/* 给 select 单独补上失去的外壳颜色 */
.modern-form :deep(.el-select__wrapper) {
  padding: 0 16px;
  background: #F4F0FF !important;
  box-shadow: 0 0 0 1px #E9D5FF !important;
}

.modern-form :deep(.el-input__inner), .modern-form :deep(.el-date-editor .el-input__inner) { font-size: 15px; }

/* Focus 状态投影 */
.modern-form :deep(.el-input__wrapper.is-focus), 
.modern-form :deep(.el-textarea__inner:focus),
.modern-form :deep(.el-select__wrapper.is-focused),
.modern-form :deep(.el-date-editor.el-input__wrapper.is-focus) {
  background: white;
  border-color: #8B5CF6;
  box-shadow: 0 0 0 4px #DDD6FE;
}

/* AI智能填充后的发光效果 */
.is-ai-filled :deep(.el-input__wrapper), .is-ai-filled.textarea-wrapper :deep(.el-textarea__inner) {
  border-color: #DDD6FE;
  box-shadow: 0 0 0 1.5px #C4B5FD;
}
.is-ai-filled :deep(.el-input__wrapper) {
  padding-right: 40px;
}
.is-ai-filled.textarea-wrapper :deep(.el-textarea__inner) {
  padding-right: 120px;
}

.urgent-switch-wrapper {
  margin: 16px 0 24px;
  padding: 16px;
  background: #FEF2F2;
  border-radius: 12px;
  border: 1px dashed #FCA5A5;
}
.urgent-switch-wrapper :deep(.el-switch__label) {
  font-weight: 600;
  color: #DC2626 !important;
}
.ai-hint-icon {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #8B5CF6;
  font-size: 18px;
  animation: bounceGlow 2s infinite;
  z-index: 10;
}

.full-width-select, .full-width-picker { width: 100%; }


/* ================= 确认发布操作区 ================= */
.confirm-status-area {
  text-align: center;
  padding: 40px 20px;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}
.status-icon-wrapper {
  width: 72px;
  height: 72px;
  background: var(--bg-color);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  color: var(--text-light);
  margin-bottom: 24px;
  transition: all 0.3s;
}
.status-icon-wrapper.ready {
  background: var(--primary-light);
  color: var(--primary-color);
}
.confirm-status-area h3 {
  font-size: 20px;
  font-weight: 700;
  color: var(--text-main);
  margin-bottom: 12px;
}
.confirm-status-area p {
  font-size: 14px;
  color: var(--text-regular);
  line-height: 1.6;
}

.vertical-actions {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: auto;
}
.vertical-actions .full-width {
  width: 100%;
  height: 56px;
  font-size: 16px;
  font-weight: bold;
}
.cancel-btn {
  border: 1px solid transparent; /* 移除太深的边框 */
  background: #F1F5F9;
  color: var(--text-regular);
  margin-left: 0 !important; /* 覆盖 el-button 的相邻 margin */
}
.cancel-btn:hover { background: #E2E8F0; }

.submit-btn {
  border: none;
  box-shadow: 0 10px 20px -5px rgba(0,0,0,0.2);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
.submit-btn:not(:disabled):hover {
  transform: translateY(-4px);
  box-shadow: 0 15px 25px -5px rgba(0,0,0,0.3);
}
.submit-btn.lost { background: linear-gradient(135deg, #F87171 0%, #EF4444 100%); }
.submit-btn.found { background: linear-gradient(135deg, #34D399 0%, #10B981 100%); }

/* 响应式适配 */
@media (max-width: 900px) {
  .layout-three-col {
    flex-direction: column;
    margin-top: -30px;
  }
}

@media (max-width: 768px) {
  .hero-header { padding: 40px 16px 80px; }
  .modern-form .form-row { flex-direction: column; gap: 0; }
  .content-card { padding: 24px 16px; }
  .bottom-actions { flex-direction: column-reverse; }
  .bottom-actions .el-button { width: 100%; margin-left: 0; }
  .floating-steps { padding: 10px 16px; }
}
</style>
