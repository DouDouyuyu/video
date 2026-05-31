# 视频流开发——视觉大模型

```
# 视频智能分析系统（
## 📁 项目结构
​```text
├── 1.mp4        # 测试用视频文件
├── 1.py         # 对视频流进⾏灰度处理
├── 2.py         # 智谱 GLM-4V-Flash API 视频分析（可直接运行）
└── stream.py    # YOLO 实时姿态检测代码
```

------

## ✨ 各文件说明

### 1.1.py —— 视频灰度化（入门案例） 

**功能**：读取视频 → 逐帧转灰度 → 显示/保存灰度视频 

- **技术**：纯 OpenCV，无深度学习依赖 
- **用途**：熟悉视频逐帧处理流程  灰度化是后续边缘检测/特征提取的基础 

### 2. 2.py

- **功能**：视频自动抽帧 + 大模型逐帧分析
- **模型**：智谱 AI glm-4v-flash（永久免费多模态模型）
- 特点： 
  - 无需本地大模型，纯 API 调用，对电脑配置无要求
  - 自动限制帧数，避免 Token 溢出
  - 逐帧分析并输出画面描述
  - 支持自定义抽帧间隔和最大分析帧数

### 3. stream.py - YOLO 实时姿态检测

- **功能**：仅使用 YOLOv8 进行视频 / 摄像头实时人体骨架检测
- 特点： 
  - 不依赖大模型，运行速度快
  - 可单独运行，用于测试视频流和 OpenCV 窗口
  - 支持 RTSP 流 / 本地视频 / 摄像头

------

## 🚀 快速开始

### 1. 安装依赖

```
pip install opencv-python pillow langchain langchain-openai ultralytics
```

### 2. 运行 2.py（API 版视频分析）

1. 前往 [智谱 AI 开放平台](https://link.wtturl.cn/?target=https%3A%2F%2Fopen.bigmodel.cn%2F&scene=im&aid=497858&lang=zh) 注册并获取 API Key

2. 在 2.py 中填入你的 API Key 和视频路径

3. 运行： 

   ```
   python 2.py
   ```

<img width="1704" height="608" alt="0fa2d382cdaa4646b983646405795022" src="https://github.com/user-attachments/assets/8188e403-13df-4417-bb60-b313fd6d7afd" />


### 3. 运行 stream.py（纯 YOLO 姿态检测）

```
python stream.py
```

- 默认读取摄像头，可修改代码读取本地视频或 RTSP 流

------

## 📌 配置说明（以 2.py 为例）

```
API_KEY = "sk-你的智谱API密钥"  # 必填
VIDEO_PATH = "1.mp4"           # 你的视频文件路径
FRAME_INTERVAL = 30            # 抽帧间隔，每30帧分析1帧
MAX_FRAMES = 20                # 最大分析帧数，防止Token溢出
```

------

## 🧩 技术栈

- Python 3.8+
- OpenCV（视频处理）
- LangChain + OpenAI SDK（API 调用）
- 智谱 GLM-4V-Flash（多模态大模型）
- YOLOv8（人体姿态检测）
