# Open API + DB + Web 연동 프로젝트 실습

# ===========================================================
#  [모듈 구성]
#  - app.py : 메인 모듈 (웹 화면)
#  - meal_api.py : Open API 호출
#  - meal_db.py : DB 처리
# ===========================================================

# ===========================================================
#  [실행 순서]
#  - 일자 선택 -> [급식 조회하기] 버튼
#  - 먼저 DB 조회, DB에 없으면 API 호출 후 DB 저장
#  - 화면에 급식 정보 출력
# ===========================================================

import streamlit as st
import pandas as pd
from datetime import date

import meal_db
from meal_api import get_food_info

try:
    st.title("🍚 급식 조회 앱")
    COLUMNS = ["일자", "구분", "메뉴", "칼로리"]

    selected = st.date_input("조회일자", value=date.today())

    # DB 초기화
    if "init_db" not in st.session_state:
        st.session_state.init_db = True
        meal_db.init_db()

    if st.button("급식 조회하기"):
        ymd = selected.strftime("%Y%m%d")

        # DB에서 급식 정보 조회
        rows = meal_db.load_meals(ymd)

        if not rows:
            # DB에 없는 경우 API 호출
            rows = get_food_info(ymd)
            if not rows:
                st.info("해당 일자의 급식 정보가 없습니다.")
            else:
                meal_db.save_meal(rows)
                print(f"{ymd} 급식 {len(rows)}건을 DB에 저장했습니다.")

        # 급식 정보 출력
        if rows:
            st.divider()
            df = pd.DataFrame(rows, columns=COLUMNS)
            st.dataframe(df, hide_index=True)

except Exception as e:
    st.error(f"급식 정보를 가져오지 못했습니다.")
    print(f"에러 메시지: {e}")







import requests
import streamlit as st
import pandas as pd
# python -m streamlit run app.py
st.title("API 데이터 조회")
if st.button("조회하기"):
    try:
        # 1. Teacher's API request URL.
        # If the link is a documentation page,
        # find "요청 URL" inside that page.
        url = "API 요청 URL"

        # 2. Follow the documentation's 요청변수.
        # Replace the key parameter name and its value.
        # Add any other required parameters here.
        # If no parameters are needed, use params = {}.
        params = {
            "인증키_파라미터명": "내 인증키",
            # "dataType": "JSON",
        }

        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            raise Exception(f"요청 실패: {response.status_code}")

        data = response.json()

        # 3. FIRST: display the response to inspect its structure.
        st.write(data)

        # 4. If a TABLE is required:
        # After inspecting data, uncomment and adapt ONE option.

        # Option A: {"items": [{...}, {...}]}
        # df = pd.DataFrame(data["items"])
        # st.dataframe(df, hide_index=True)

        # Option B: [{...}, {...}]
        # df = pd.DataFrame(data)
        # st.dataframe(df, hide_index=True)

        # Option C: one record {"name": "...", "value": ...}
        # df = pd.DataFrame([data])
        # st.dataframe(df, hide_index=True)

        # Nested example:
        # {"response": {"body": {"items": [{...}]}}}
        # df = pd.DataFrame(data["response"]["body"]["items"])
        # st.dataframe(df, hide_index=True)

    except Exception as e:
        st.error(f"오류 발생: {e}")






















































# import streamlit as st
# import pandas as pd

# # from api import get_api_info


# st.title("Open API 데이터 조회")

# # [수정 5] API에서 선택한 세 항목과 같은 순서
# COLUMNS = ["항목1", "항목2", "항목3"]

# if st.button("데이터 조회하기"):
#     try:
#         rows = get_api_info()

#         if rows:
#             df = pd.DataFrame(
#                 rows,
#                 columns=COLUMNS
#             )

#             st.dataframe(
#                 df,
#                 hide_index=True
#             )
#         else:
#             st.info("조회된 데이터가 없습니다.")

#     except Exception as e:
#         st.error("데이터를 가져오지 못했습니다.")
#         print(f"에러 메시지: {e}")
