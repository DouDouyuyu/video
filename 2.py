import os
import cv2
import base64
from PIL import Image
from langchain_openai import ChatOpenAI

# ---------------------- 配置区（你只改这里）----------------------
API_KEY = "198ea24aceac421fb475db66db11ed06.4YeiHHwG8BYBNEUN"  # 你的智谱API Key
VIDEO_PATH = "rtsp://127.0.0.1:25544/input"  # 你的视频路径
FRAME_INTERVAL = 30  # 每30帧抽1帧（大幅降低抽帧数量）
MAX_FRAMES = 20  # 最多分析20帧，避免token溢出
# -------------------------------------------------------------------

# 1. 初始化智谱免费多模态模型 GLM-4V-Flash
llm = ChatOpenAI(
    base_url="https://open.bigmodel.cn/api/paas/v4",
    openai_api_key=API_KEY,
    model="glm-4v-flash",
    temperature=0.7,
    max_tokens=512  # 降低单帧输出token数，给输入留空间
)

# 2. 视频抽帧函数（限制最大帧数）
def extract_frames(video_path, interval=30, max_frames=20):
    cap = cv2.VideoCapture(video_path)
    frames = []
    count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if count % interval == 0 and len(frames) < max_frames:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb)
            frames.append(img)
        count += 1
        if len(frames) >= max_frames:
            break
    cap.release()
    return frames

# 3. 图像转base64（API需要）
def img_to_base64(img):
    import io
    buf = io.BytesIO()
    img.save(buf, format="JPEG")
    return base64.b64encode(buf.getvalue()).decode("utf-8")

# 4. 分析单帧（带错误捕获）
def analyze_frame(img, prompt="请用1-2句话描述这张图片的内容"):
    try:
        b64 = img_to_base64(img)
        message = [
            {"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
            ]}
        ]
        res = llm.invoke(message)
        return res.content
    except Exception as e:
        return f"分析失败：{str(e)}"

# ---------------------- 运行 ----------------------
if __name__ == "__main__":
    print("正在抽帧...")
    frames = extract_frames(VIDEO_PATH, interval=FRAME_INTERVAL, max_frames=MAX_FRAMES)
    print(f"抽帧完成，共 {len(frames)} 帧")

    print("\n===== 逐帧分析结果 =====")
    for i, frame in enumerate(frames):
        print(f"\n【第{i+1}帧】")
        txt = analyze_frame(frame)
        print(txt)