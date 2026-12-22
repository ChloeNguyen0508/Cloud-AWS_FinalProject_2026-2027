"""Kịch bản test hệ thống 3 tầng, chạy từ ngoài Internet (CloudShell).

Cách chạy: python3 run-tests.py <IP public của web server>
Chỉ dùng thư viện có sẵn của Python, không cần cài thêm.
"""
import socket
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

if len(sys.argv) != 2:
    sys.exit("Cách chạy: python3 run-tests.py <IP public của web server>")

WEB = sys.argv[1]
APP = "10.0.11.227"
RDS = "mtv-db.ctegus2cybft.us-east-1.rds.amazonaws.com"
ket_qua = []


def tai_trang(duong_dan):
    """Tải 1 trang, trả về (thành công hay không, nội dung, số mili giây)."""
    t = time.perf_counter()
    try:
        with urllib.request.urlopen(f"http://{WEB}{duong_dan}", timeout=20) as r:
            noi_dung = r.read().decode("utf-8")
            ok = r.status == 200
    except OSError as loi:
        noi_dung, ok = str(loi), False
    return ok, noi_dung, (time.perf_counter() - t) * 1000


def cong_mo(may, cong):
    """Thử kết nối tới 1 cổng trong 5 giây, True là kết nối được."""
    try:
        with socket.create_connection((may, cong), timeout=5):
            return True
    except OSError:
        return False


def ghi(ten, dat, chi_tiet):
    ket_qua.append(dat)
    print(f"{'PASS' if dat else 'FAIL'} | {ten} | {chi_tiet}")


def do_tai(duong_dan, tong, song_song):
    """Gửi nhiều yêu cầu cùng lúc rồi tính thời gian phản hồi."""
    bat_dau = time.perf_counter()
    with ThreadPoolExecutor(song_song) as nhom:
        kq = list(nhom.map(lambda _: tai_trang(duong_dan), range(tong)))
    giay = time.perf_counter() - bat_dau
    ms = sorted(k[2] for k in kq)
    tot = sum(k[0] for k in kq)
    print(f"  {duong_dan}: {tong} yêu cầu, {song_song} cùng lúc, thành công {tot}/{tong}")
    print(f"  trung bình {sum(ms) / tong:.0f} ms, p95 {ms[int(tong * 0.95) - 1]:.0f} ms, "
          f"chậm nhất {ms[-1]:.0f} ms, {tong / giay:.1f} yêu cầu/giây")
    return tot == tong


print("MSSV 24110144 -", time.strftime("%d/%m/%Y %H:%M:%S UTC", time.gmtime()))
print("--- A. Chức năng ---")
ok, nd, ms = tai_trang("/")
ghi("T1 Trang chủ qua web và app", ok and "24110144" in nd, f"{ms:.0f} ms")
ok, nd, ms = tai_trang("/health")
ghi("T2 App server còn sống", ok and '"ok"' in nd, f"{ms:.0f} ms")
ok, nd, ms = tai_trang("/db")
ghi("T3 Ghi và đọc RDS qua 3 tầng", ok and "thành công" in nd, f"{ms:.0f} ms")

print("--- B. Bảo mật, thử từ Internet ---")
for ten, may, cong in [
    ("T4 Không SSH được vào web server", WEB, 22),
    ("T5 Không vào được cổng 8080 của web server", WEB, 8080),
    ("T6 Không gọi thẳng được app server", APP, 8080),
    ("T7 Không gọi thẳng được RDS", RDS, 3306),
]:
    mo = cong_mo(may, cong)
    ghi(ten, not mo, f"cổng {cong} {'MỞ' if mo else 'bị chặn'}")

print("--- C. Đo tốc độ ---")
dat = do_tai("/", 200, 10)
ghi("T8 Tải trang chủ", dat, "không có lỗi" if dat else "có yêu cầu lỗi")
dat = do_tai("/db", 100, 5)
ghi("T9 Tải trang đọc ghi database", dat, "không có lỗi" if dat else "có yêu cầu lỗi")

print(f"KẾT QUẢ: {sum(ket_qua)}/{len(ket_qua)} PASS")
