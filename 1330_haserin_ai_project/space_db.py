# DB 모듈
# SQLite 데이터 저장 및 조회

import os
import sqlite3


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "space.db")


# 1. DB 테이블 생성
def init_db():
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS spaces (
                space_date TEXT PRIMARY KEY,
                url TEXT NOT NULL,
                explanation TEXT NOT NULL,
                image_url TEXT DEFAULT ''
            )
        """)

        # 이전 버전의 DB를 가져오는 경우에도 사용할 수 있도록 확인
        cur.execute("PRAGMA table_info(spaces)")
        columns = cur.fetchall()

        has_image_url = False

        for column in columns:
            if column[1] == "image_url":
                has_image_url = True

        if not has_image_url:
            cur.execute(
                "ALTER TABLE spaces ADD COLUMN image_url TEXT DEFAULT ''"
            )

        conn.commit()

    except sqlite3.Error as e:
        print("DB 오류:", e)
        raise

    finally:
        if conn is not None:
            conn.close()


# 2. 선택한 날짜의 데이터 조회
def load_space(ymd):
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute(
            """
            SELECT space_date, url, explanation, image_url
            FROM spaces
            WHERE space_date = ?
            """,
            (ymd,)
        )

        return cur.fetchall()

    except sqlite3.Error as e:
        print("DB 오류:", e)
        raise

    finally:
        if conn is not None:
            conn.close()


# 3. 데이터 저장: 같은 날짜는 덮어쓰기
def save_space(rows):
    conn = None

    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.executemany(
            """
            INSERT OR REPLACE INTO spaces
                (space_date, url, explanation, image_url)
            VALUES (?, ?, ?, ?)
            """,
            rows
        )

        conn.commit()

    except sqlite3.Error as e:
        print("DB 오류:", e)

        if conn is not None:
            conn.rollback()

        raise

    finally:
        if conn is not None:
            conn.close()
