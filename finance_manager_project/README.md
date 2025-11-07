1. Tạo môi trường ảo (virtual environment)
python -m venv venv


Kích hoạt môi trường ảo:

Windows:

venv\Scripts\activate


macOS / Linux:

source venv/bin/activate

2. Cài Flask và thư viện MySQL

Chạy:

pip install -r requirements.txt

3. Tạo database MySQL

Mở MySQL (bằng MySQL Workbench hoặc terminal) và chạy lệnh:

CREATE DATABASE personal_finance CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE personal_finance;

CREATE TABLE giao_dich (
    id INT AUTO_INCREMENT PRIMARY KEY,
    so_tien DECIMAL(15,2) NOT NULL,
    ngay DATE NOT NULL,
    mo_ta VARCHAR(255)
);

INSERT INTO giao_dich (so_tien, ngay, mo_ta)
VALUES
(500000, '2025-08-01', 'Tiền lương'),
(-200000, '2025-08-02', 'Mua thực phẩm');

hoặc copy file init_db.sql vào mySQL rồi run

4. Chỉnh config

Mở file config.py và sửa:

passwd="MẬT_KHẨU_MYSQL_CỦA_BẠN"


Thay MẬT_KHẨU_MYSQL_CỦA_BẠN bằng mật khẩu MySQL thật của bạn.

5. Chạy Flask

Trong terminal:

python app.py


Nếu thấy:

Running on http://127.0.0.1:5000/


thì mở trình duyệt và truy cập:

http://127.0.0.1:5000/

