CREATE DATABASE finance_manager CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE finance_manager;

-- users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- theloai
CREATE TABLE theloai (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tentheloai VARCHAR(100) NOT NULL,
    loai ENUM('thu','chi','vay','no') NOT NULL
);

-- khoanthu
CREATE TABLE khoanthu (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tenkhoanthu VARCHAR(100) NOT NULL,
    so_tien DECIMAL(15,2) NOT NULL,
    ngay_thu DATE NOT NULL,
    ghi_chu TEXT,
    theloai_id INT,
    user_id INT,
    FOREIGN KEY (theloai_id) REFERENCES theloai(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- khoanchi
CREATE TABLE khoanchi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tenkhoanchi VARCHAR(100) NOT NULL,
    so_tien DECIMAL(15,2) NOT NULL,
    ngay_chi DATE NOT NULL,
    ghi_chu TEXT,
    theloai_id INT,
    user_id INT,
    FOREIGN KEY (theloai_id) REFERENCES theloai(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- khoanvay
CREATE TABLE khoanvay (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tenkhoanvay VARCHAR(100) NOT NULL,
    so_tien DECIMAL(15,2) NOT NULL,
    lai_suat FLOAT,
    ngay_vay DATE NOT NULL,
    ngay_tra DATE,
    trang_thai VARCHAR(50),
    ghi_chu TEXT,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- khoanno
CREATE TABLE khoanno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tenkhoanno VARCHAR(100) NOT NULL,
    so_tien DECIMAL(15,2) NOT NULL,
    lai_suat FLOAT,
    ngay_cho_no DATE NOT NULL,
    ngay_thu_no DATE,
    trang_thai VARCHAR(50),
    ghi_chu TEXT,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
