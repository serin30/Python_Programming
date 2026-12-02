# Space Buddy 웹 화면
# 실행: python -m streamlit run app.py
import review_ai
import os
import streamlit as st
import pandas as pd
from datetime import date, datetime

import space_db
import review_db
from space_api import get_space_info
from PIL import Image

import character_ai as ai
import character_db as db

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CAPTURE_DIR = os.path.join(DATA_DIR, "captures")
os.makedirs(CAPTURE_DIR, exist_ok=True)

terms = {
    "Planet": "행성",
    "Dust": "먼지 구름",
    "Asteroid": "소행성",
    "Galaxy": "은하",
}

try:
    st.title("🚀 Space Buddy‧₊˚✩ 🪐✩˚₊‧")

    selected = st.date_input(
        "조회일자",
        value=date.today(),
        min_value=date(1995, 6, 16),
        max_value=date.today()
    )

    # DB 초기화: 현재 접속에서 한 번 실행
    if "init_db" not in st.session_state:
        space_db.init_db()
        st.session_state.init_db = True

    if st.button("우주 콘텐츠 조회하기"):
        ymd = selected.strftime("%Y-%m-%d")

        # 먼저 DB에서 조회
        rows = space_db.load_space(ymd)

        # DB에 없으면 API 호출 후 저장
        if not rows:
            rows = get_space_info(ymd)

            if rows:
                space_db.save_space(rows)
                print(f"{ymd} 정보 {len(rows)}건을 DB에 저장했습니다.")

        # 조회 결과 출력
        if rows:
            st.divider()
            st.subheader("🌌 선택한 날의 우주")

            # rows[0]: 첫 번째 기록
            # [0]: 날짜, [1]: 링크, [2]: 설명, [3]: 이미지 주소
            st.write("날짜:", rows[0][0])
            st.markdown(f"[🔗 콘텐츠 보러 가기]({rows[0][1]})")

            if rows[0][3]:
                st.image(rows[0][3])

            st.subheader("📖 설명")

            # 설명에서 HTML 태그 제거
            explanation = rows[0][2]
            clean_text = ""
            inside_tag = False

            for character in explanation:
                if character == "<":
                    inside_tag = True
                elif character == ">":
                    inside_tag = False
                    clean_text += " "
                elif not inside_tag:
                    clean_text += character

            st.write(clean_text)

        else:
            st.info("해당 일자의 우주 정보가 없습니다.")

except Exception as e:
    st.error("우주 정보를 가져오지 못했습니다.")
    print(f"에러 메시지: {e}")

# ===========================================================
# AI 우주 콘텐츠 리뷰 분석
# ===========================================================


st.divider()
try:
    review_db.init_db()
    ymd = selected.strftime("%Y-%m-%d")

    st.subheader("💬 우주 콘텐츠 리뷰")
    st.write("리뷰 대상 날짜:", ymd)
    st.write("우주 콘텐츠를 보고 느낀 점을 작성해 주세요.")

    with st.form("space_review_form"):
        review = st.text_input("리뷰:")
        submitted = st.form_submit_button("리뷰 분석하기")

    if submitted:
        review = review.strip()

        if not review:
            st.warning("리뷰를 입력해 주세요.")
        else:
            try:
                with st.spinner("리뷰 분석하는 중..."):
                    label, score = review_ai.classify(review)
                    review_db.save_review(ymd, review, label, score)
                st.write("AI 분류:", label)
                st.write(f"모델 신뢰도: {score:.1%}")
            except Exception as e:
                st.error("리뷰 분석에 실패했습니다.")
                st.write(str(e))
    st.divider()

    st.header("3. 리뷰 검색")

    search_label = st.radio("분류", ["전체", "긍정", "부정"], horizontal=True)
    # 리뷰 조회
    review_rows = review_db.load_reviews(
        ymd,
        label=None if search_label == "전체" else search_label
    )

    # 리뷰 DataFrame
    review_df = pd.DataFrame(
        review_rows,
        columns=["번호", "일자", "리뷰", "분류", "확률", "작성시각"]
    )

    st.dataframe(review_df, width="stretch", hide_index=True)

except Exception as e:
    st.error(f"실행 중 오류가 발생했습니다.")
    print(f"에러 메시지: {e}")

st.divider()
try:
    st.title("🪐이미지 파일 분류")

    # DB 초기화
    # 이미지 DB 초기화
    os.makedirs(CAPTURE_DIR, exist_ok=True)
    db.init_db()

    uploaded = st.file_uploader(
        "분류할 이미지 파일을 선택하세요.", type=["jpg", "jpeg", "png"])

    if uploaded is None:
        st.info("이미지 파일을 선택하세요.")
    else:
        image = Image.open(uploaded).convert("RGB")
        st.image(image, width=400)

        with st.spinner("분류하는 중..."):
            label, score = ai.classify(image)

        st.subheader(f"분류 결과 : {terms[label]} ({score:.0%})")

        if st.button("DB 저장하기"):
            file = f"{label}_{datetime.now():%Y%m%d_%H%M%S}.jpg"
            image.save(os.path.join(CAPTURE_DIR, file))

            db.save_detection(label, score, file)
            st.success("저장했습니다.")
    st.divider()
    st.header("이미지 검색")

    choices = {"전체": None}
    for eng, kor in terms.items():
        choices[kor] = eng

    choice = st.radio("분류", list(choices), horizontal=True)

    rows = db.load_detections(name=choices[choice])

    if rows:
        df = pd.DataFrame(
            rows,
            columns=["번호", "종류", "확률", "사진"]
        )

        # on_select="rerun" : 행을 선택하면 화면 코드를 다시 실행하고, 선택한 행 번호를 event로 돌려줌
        event = st.dataframe(df, width="stretch", hide_index=True,
                             on_select="rerun", selection_mode="single-row")

        if st.button("사진 보기"):
            selected = event.selection.rows         # 선택한 행의 위치 목록

            if not selected:
                st.warning("사진을 볼 행을 선택하세요.")
            else:
                row = df.iloc[selected[0]]
                st.image(os.path.join(CAPTURE_DIR, row["사진"]), width=200)

except Exception as e:
    st.error("실행 중 오류가 발생했습니다.")
    print(f"에러 메시지: {e}")
