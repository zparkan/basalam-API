-- ساخت دیتابیس (در psql یا pgAdmin اجرا کنید؛ فقط یک بار)
-- CREATE DATABASE library_db;

-- بعد از اتصال به library_db، جدول را بسازید:
CREATE TABLE IF NOT EXISTS books (
    id     SERIAL PRIMARY KEY,
    title  VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    year   INTEGER
);
