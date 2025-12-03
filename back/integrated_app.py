from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import os
import time

app = Flask(__name__)
CORS(app)

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# --- 실제 모델 호출 자리 ---
def find_similar_eyes(image_path: str):
    """
    TODO: 나중에 model_similarity/search.py 의 함수를 불러와서
          유사도 계산 + 병원/의사 추천 결과를 return 하세요.
          지금은 더미 데이터를 반환합니다.
    """
    # 예시 더미 결과
    return {
        "query_image": os.path.basename(image_path),
        "hospitals": [
            {"name": "서울 캡스톤성형외과", "rating": 4.9, "address": "서울 강남구 어딘가", "lat": 37.4979, "lng": 127.0276},
            {"name": "강남 라인업의원", "rating": 4.7, "address": "서울 강남구 어딘가2", "lat": 37.5021, "lng": 127.0262},
            {"name": "부산 더뷰티클리닉", "rating": 4.8, "address": "부산 해운대구 어딘가", "lat": 35.1632, "lng": 129.1630},
        ]
    }

@app.route("/health")
def health():
    return jsonify({"status": "ok", "ts": int(time.time())})

@app.route("/analyze", methods=["POST"])
def analyze():
    if "image" not in request.files:
        return jsonify({"error": "no file field 'image'"}), 400

    f = request.files["image"]
    if f.filename == "":
        return jsonify({"error": "empty filename"}), 400

    save_path = os.path.join(UPLOAD_DIR, f.filename)
    f.save(save_path)

    # (선택) 이미지 열어보기
    try:
        _ = Image.open(save_path).convert("RGB")
    except Exception as e:
        return jsonify({"error": f"invalid image: {e}"}), 400

    result = find_similar_eyes(save_path)
    return jsonify(result)
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
