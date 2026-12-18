# 💻 Python Programming Practice

> 📒 2026학년도 1학년 2학기 **Python 프로그래밍** 수업에서 학습한 실습코드 Repository입니다.

---

## 🛠️ Development Environment

| 항목 | 내용 |
| - | - |
| 🔦Programming Language | Python |
| ✂️ Interpreter | Python 3.14 |
| 🔨 IDE | Visual Studio Code |
| 🛠️ Version Control | Git |


## 📖 Learning Contents

### 1️⃣ 자료형

* 변수 선언
* 기본 자료형 : 숫자형(정수형, 실수형), 불리언, 문자열
* 컬렉션 자료형 : 리스트, 튜플, 딕셔너리, 집합

### 2️⃣ 연산자

* 산술 연산자
* 복합 대입 연산자
* 비교 연산자
* 논리 연산자
* 비트 연산자
* 멤버십 연산자
* 삼항 연산자

### 3️⃣ 제어문

* 조건문 : if, match문(3.10이상)
* 반복문 : while, for문

### 4️⃣ 컬렉션

* 리스트
* 튜플
* 딕셔너리
* 집합

### 5️⃣ 함수

* 기본 함수
* 전역 변수, 지역 변수
* 함수 인자 전달 방식
* 재귀 함수

### 6️⃣ 모듈

* 모듈
* 패키지

### 7️⃣ 클래스

* 클래스 기초
* 생성자
* 인스턴스 변수, 메소드
* 클래스 변수, 메소드
* 상속
* 메소드 오버라이딩
* 다형성

### 8️⃣ 예외 처리

* 예외 처리
* 예외 발생

### 9️⃣ 파일

* 파일 쓰기
* 파일 읽기
* JSON 파일 직렬화, 역직렬화

### 🔟 프로젝트

#### 🚀 Space Buddy‧₊˚✩ 🪐✩˚₊‧

[`1330_haserin_ai_project/`](./1330_haserin_ai_project/)

NASA Open API와 AI 모델을 활용해 우주 콘텐츠 조회, 리뷰 분석, 우주 이미지 분류 기능을 제공하는
**DB(SQLite) + OpenAPI + AI 모델 + WEB(Streamlit)** 통합 프로젝트입니다.

**프로젝트 구조**

```text
1330_haserin_ai_project/
├── app.py            # Streamlit 통합 웹 화면
├── space_api.py      # NASA Open API 호출
├── space_db.py       # 우주 콘텐츠 SQLite 처리
├── review_ai.py      # 리뷰 감성 분석 모델
├── review_db.py      # 리뷰 SQLite 처리
├── character_ai.py   # 우주 이미지 분류 모델
├── character_db.py   # 이미지 분류 SQLite 처리
├── train_space.py    # 이미지 분류 모델 학습
├── space.db          # 우주 콘텐츠 데이터베이스
├── data/             # 데이터베이스 및 분류 이미지
├── dataset/          # 행성, 먼지 구름, 소행성, 은하 학습 이미지
└── model/            # 텍스트 및 이미지 분류 모델
```

**주요 기능**

* 날짜를 선택하여 NASA 우주 콘텐츠 조회
* 기존 조회 결과는 SQLite에 저장 후 재사용
* 우주 콘텐츠에 대한 리뷰 작성 및 긍정/부정 분류
* 리뷰 분류 및 신뢰도 저장과 분류별 검색
* 행성, 먼지 구름, 소행성, 은하 이미지 분류
* 분류 결과와 이미지 파일 정보 저장 및 검색

**실행 방법**

```bash
cd 1330_haserin_ai_project
python -m streamlit run app.py
```

### ⚙️ 공통 기술 구성

| 구성 요소 | 사용 기술 |
| --- | --- |
| 웹 화면 | Streamlit |
| 데이터베이스 | SQLite |
| Open API | Requests |
| 데이터 출력 | pandas |
| 텍스트 AI | Transformers, PyTorch |
| 이미지 AI | Transformers, PyTorch, Pillow |

### 📦 공통 패키지 설치

```bash
python -m pip install streamlit pandas requests python-dotenv transformers torch pillow
```
