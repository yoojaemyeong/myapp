from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return """
    <h1>🐳 GHCR 배포 성공!</h1>
    <p>GitHub Container Registry에서 실행 중입니다.</p>
    """

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)