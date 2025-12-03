# model.py

import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np

# AI 모델 로딩 및 예측을 수행하는 함수
def predict(image_path):
    print(f"Predicting for image at: {image_path}")  # 예측 전 이미지 경로 확인
    
    # 이미지 로딩 및 전처리
    img = image.load_img(image_path, target_size=(224, 224))  # 모델의 입력 크기에 맞게 이미지 크기 조정
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)  # 배치 차원 추가 (모델에 맞게)
    img_array /= 255.0  # 정규화 (모델에 맞는 전처리)

    # 모델 불러오기 (예시로 model.h5 파일 사용)
    model = tf.keras.models.load_model('model.h5')

    # 예측 수행
    prediction = model.predict(img_array)
    
    # 예측 결과를 반환 (예시로, '쌍꺼풀 있음' 또는 '없음'을 반환)
    if prediction[0] > 0.5:  # 이 부분은 실제 모델에 맞게 조정해야 함
        return "쌍꺼풀 있음"
    else:
        return "쌍꺼풀 없음"
