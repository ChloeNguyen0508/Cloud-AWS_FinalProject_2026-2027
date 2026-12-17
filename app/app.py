import socket
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/") # hiện trang web 
def home():
    may = socket.gethostname()
    return f"""
    <h1>Multi-Tier VPC Demo</h1>
    <p>Sinh viên: Nguyễn Huỳnh Minh Tuyết - 24110144</p>
    <p>Trang này do app server {may} trả về, đi qua web server Nginx.</p>
    """


@app.route("/health") #/health báo app còn sống hay không
def health():
    return jsonify(status="ok", server=socket.gethostname())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080) #host="0.0.0.0" nhận kết nối từ máy khác, không chỉ từ chính nó.