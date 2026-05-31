import cv2
import subprocess
from ultralytics import YOLO

# 流地址不用改
rtsp_input_url = "rtsp://127.0.0.1:25544/input"
rtsp_output_url = "rtsp://127.0.0.1:25544/output"

# 你的D盘本地骨骼模型
model = YOLO("D:/learning/model/1/案例六/yolov8n-pose.pt")

# ✅ 严格匹配你真实视频 720×1280，和帧输出完全一致
ffmpeg_cmd = [
    'ffmpeg',
    '-y',
    '-f', 'rawvideo',
    '-pix_fmt', 'bgr24',
    '-s', '720x1280',
    '-r', '30',
    '-i', '-',
    '-c:v', 'libx264',
    '-preset', 'ultrafast',
    '-tune', 'zerolatency',
    '-f', 'rtsp',
    rtsp_output_url
]

cap = cv2.VideoCapture(rtsp_input_url)
process = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 骨骼检测
    results = model(frame)
    frame_result = results[0].plot()

    # 强制把检测后画面缩回到720×1280，解决尺寸不匹配！
    frame_result = cv2.resize(frame_result, (720, 1280))

    try:
        process.stdin.write(frame_result.tobytes())
    except:
        break

cap.release()
process.stdin.close()
process.wait()