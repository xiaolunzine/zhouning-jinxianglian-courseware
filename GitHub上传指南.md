# GitHub 上传指南

## 📋 前置准备

1. 拥有一个 GitHub 账号（你的用户名是：小伦津）
2. 登录 GitHub：https://github.com

---

## 🚀 上传步骤

### 第一步：创建仓库

1. 打开 https://github.com/new
2. 填写信息：
   - **Repository name**: `zhouning-jinxianglian-courseware`
   - **Description**: `周宁后洋村金线莲林下经济地理教学课件`
   - **Public** 选择
   - ✅ 勾选 "Add a README file"
   - 点击 **Create repository**

### 第二步：上传文件

方法A - 直接上传（适合文件较少）：
1. 在仓库页面点击 **"Add file"** → **"Upload files"**
2. 拖拽以下文件到上传区域：

需要上传的核心文件：
```
课件_互动版_真实资源.html    （互动课件主文件）
作业说明_数智赋能版.md        （作业说明文档）
VR体验记录表.md              （VR体验记录表）
标准录音视频版_带字幕.mp4    （教学视频）
周宁后洋村地形气候介绍.mp4   （原始视频）
1.jpg ~ 8.jpg                （图片素材）
audio_location.wav           （AI语音-地理位置）
audio_climate.wav            （AI语音-气候特征）
vr_qrcode.png                （VR二维码）
720实景VRindex.html          （VR全景页面）
```

方法B - 使用 Git 命令行（适合文件较多）：
```bash
# 1. 克隆空仓库
git clone https://github.com/小伦津/zhouning-jinxianglian-courseware.git

# 2. 进入文件夹
cd zhouning-jinxianglian-courseware

# 3. 复制所有文件到此处

# 4. 添加所有文件
git add .

# 5. 提交
git commit -m "添加周宁后洋村金线莲教学课件"

# 6. 推送
git push -u origin main
```

---

## 📁 文件说明

| 文件类型 | 文件名 | 说明 |
|---------|--------|------|
| 课件 | `课件_互动版_真实资源.html` | 互动课件主文件，用浏览器打开 |
| 文档 | `作业说明_数智赋能版.md` | 作业设计说明材料 |
| 文档 | `VR体验记录表.md` | VR体验记录表 |
| 视频 | `标准录音视频版_带字幕.mp4` | 带语音和字幕的教学视频 |
| 视频 | `周宁后洋村地形气候介绍.mp4` | 原始地形气候介绍视频 |
| 图片 | `1.jpg ~ 8.jpg` | 后洋村实地图片素材 |
| 音频 | `audio_location.wav` | AI语音讲解-地理位置 |
| 音频 | `audio_climate.wav` | AI语音讲解-气候特征 |
| 二维码 | `vr_qrcode.png` | VR全景入口二维码 |
| VR | `720实景VRindex.html` | VR全景体验页面 |

---

## 🌐 访问课件

上传完成后，课件将可通过以下地址访问：
```
https://小伦津.github.io/zhouning-jinxianglian-courseware/课件_互动版_真实资源.html
```

---

## ⚠️ 注意事项

1. 视频文件较大（单文件超过10MB），建议使用 Git 命令行上传
2. 图片文件较多，可以分批上传
3. 如果文件上传失败，可以将 `.gitattributes` 文件也一并上传，配置 LFS

---

## 📞 需要帮助？

如果遇到问题，请告诉我具体的错误信息，我会帮你解决！
