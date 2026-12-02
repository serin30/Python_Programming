# Open API 모듈
# 이전 프로젝트에서 사용한 NASA Science 주소를 사용합니다.
# 이 요청에는 API 키를 전달하지 않습니다.

import requests


def get_space_info(ymd):
    try:
        # 예: "2014-10-01" → "141001"
        short_date = ymd.replace("-", "")[2:]

        url = (
            "https://science.nasa.gov/wp-json/wp/v2/"
            f"apod-basic/{short_date}"
        )

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            raise Exception(f"요청 실패: {response.status_code}")

        # JSON 응답을 Python 데이터로 변환
        data = response.json()

        # 이미지 콘텐츠인 경우에만 이미지 주소 저장
        image_url = ""

        if data.get("media_type") == "image":
            image_url = data.get("hdurl") or ""

        # DB와 화면에서 사용할 순서:
        # 날짜, 콘텐츠 링크, 설명, 이미지 주소
        rows = []
        rows.append(
            (
                data["date"],
                data["url"],
                data["explanation"],
                image_url
            )
        )

        return rows

    except Exception as e:
        print(f"Open API 오류 발생: {e}")
        raise
