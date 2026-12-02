# AI 모듈
# - 파인 튜닝한 모델로 우주 정보 리뷰를 긍정 / 부정으로 분류

import os
import streamlit as st
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model", "sentiment")


@st.cache_resource(show_spinner="모델 불러오는 중...")
def get_classifier():
    return pipeline("text-classification", model=MODEL_DIR)


def classify(text):
    result = get_classifier()(text)[0]
    return result["label"], result["score"]
