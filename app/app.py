import json
import os
import socket

import boto3
import pymysql
from flask import Flask, jsonify

app = Flask(__name__)


def ket_noi_db():
    # Lấy username và password từ Secrets Manager, không ghi mật khẩu trong code
    sm = boto3.client("secretsmanager", region_name="us-east-1")
    secret = sm.get_secret_value(SecretId=os.environ["DB_SECRET_ARN"])
    tk = json.loads(secret["SecretString"])

    # Kết nối tới RDS, đường truyền được mã hóa bằng TLS
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=tk["username"],
        password=tk["password"],
        database="mtvdb",
        connect_timeout=5,
        autocommit=True,
        ssl_ca="/opt/mtv-app/global-bundle.pem",
        ssl_verify_cert=True,
        ssl_verify_identity=True,
    )


@app.route("/")
def home():
    may = socket.gethostname()
    return f"""
    <h1>Multi-Tier VPC Demo</h1>
    <p>Sinh viên: Nguyễn Huỳnh Minh Tuyết - 24110144</p>
    <p>Trang này do app server {may} trả về, đi qua web server Nginx.</p>
    <p><a href="/db">Thử đọc ghi database</a></p>
    """


@app.route("/health")
def health():
    return jsonify(status="ok", server=socket.gethostname())


@app.route("/db")
def db():
    conn = ket_noi_db()
    try:
        with conn.cursor() as cur:
            # Tạo bảng nếu chưa có
            cur.execute(
                "CREATE TABLE IF NOT EXISTS visits ("
                "id INT AUTO_INCREMENT PRIMARY KEY, "
                "server VARCHAR(100), "
                "visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
            )
            # Ghi 1 dòng mới
            cur.execute("INSERT INTO visits (server) VALUES (%s)", (socket.gethostname(),))
            # Đọc tổng số dòng và 5 dòng mới nhất
            cur.execute("SELECT COUNT(*) FROM visits")
            tong = cur.fetchone()[0]
            cur.execute("SELECT id, server, visited_at FROM visits ORDER BY id DESC LIMIT 5")
            rows = cur.fetchall()
    finally:
        conn.close()

    dong = "".join(f"<li>Lượt {r[0]}: {r[1]}, {r[2]} UTC</li>" for r in rows)
    return f"""
    <h1>Kết nối RDS MySQL thành công</h1>
    <p>Sinh viên: Nguyễn Huỳnh Minh Tuyết - 24110144</p>
    <p>Tổng số lượt truy cập đã lưu: {tong}</p>
    <ul>{dong}</ul>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)