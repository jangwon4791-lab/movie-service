# 1. Python 기반 이미지
FROM python:3.10-slim

# 2. 작업 디렉토리 설정
WORKDIR /app

# 3. 소스코드 복사
COPY . /app

# 4. 라이브러리 설치
RUN pip install --no-cache-dir -r requirements.txt

# 5. Flask 실행
CMD ["python3", "app.py"]
