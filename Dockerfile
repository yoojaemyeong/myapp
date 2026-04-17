FROM python:3.11-slim

# 작업 디렉토리 설정
WORKDIR /app

# 패키지 먼저 설치 (캐시 활용)
COPY requirements.txt .
RUN pip install -r requirements.txt

# 소스 복사
COPY app.py .

# 포트 오픈
EXPOSE 5000

# 실행
CMD ["python", "app.py"]