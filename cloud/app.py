# cloud/app.py
import os, sys
from flask import Flask, request, jsonify, send_from_directory
from ultralytics import YOLO
from gen_post import gen_post
from gen_tts import gen_tts

# 添加项目路径到系统路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
model = YOLO(r"../yolov8/runs/classify/train/weights/best.pt")  # 指向训练权重

# 确保静态文件夹存在
os.makedirs("static", exist_ok=True)


# ======= 添加根路径路由 =======
@app.route('/')
def home():
    """根路径，显示服务信息"""
    return """
    <h1>AI Plant Doctor 后端服务</h1>
    <p>服务运行正常！</p>
    <p>可用端点：</p>
    <ul>
        <li><strong>POST /upload</strong> - 上传植物图片进行病害诊断</li>
        <li><strong>GET /static/{filename}</strong> - 获取静态文件（如音频）</li>
    </ul>
    <p>当前模型: yolov8 病害分类模型</p>
    """


# =============================

@app.route("/upload", methods=["POST"])
def upload():
    """处理图片上传和病害诊断"""
    file = request.files["image"]
    path = os.path.join("static", file.filename)
    file.save(path)

    # 1. 推理
    res = model.predict(path)[0]
    disease = res.names[int(res.probs.top1)]
    conf = float(res.probs.top1conf)

    # 2. 文案
    text = gen_post(disease)

    # 3. 语音
    audio_path = f"static/{disease}_cn.mp3"

    # 如果音频文件不存在才生成
    if not os.path.exists(audio_path):
        gen_tts(text, audio_path)

    # 4. Base64 音频（无网络也能播）
    import base64
    b64_audio = ""
    if os.path.exists(audio_path):
        with open(audio_path, "rb") as audio_file:
            b64_audio = base64.b64encode(audio_file.read()).decode('utf-8')

    # 获取当前主机IP（自动适配开发环境）
    host_ip = request.host.split(':')[0] if request.host else "localhost"
    audio_url = f"http://{host_ip}:5000/{audio_path}"

    return jsonify(
        disease=disease,
        conf=conf,
        text=text,
        audio_url=audio_url,
        audio_b64=b64_audio
    )


# ======= 添加静态文件路由 =======
@app.route('/static/<path:filename>')
def serve_static(filename):
    """提供静态文件访问"""
    return send_from_directory('static', filename)


# ===============================

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)