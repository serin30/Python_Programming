# AI 모듈
# - 파인 튜닝한 이미지 분류 모델로 이미지를 뽀로로 / 크롱 / 포비로 분류

import os
import streamlit as st
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model", "space_image")

@st.cache_resource(show_spinner="모델 불러오는 중...")
def get_classifier():
    return pipeline("image-classification", model=MODEL_DIR)


def classify(image):
    result = get_classifier()(image, top_k=1)[0]
    return result["label"], result["score"]
