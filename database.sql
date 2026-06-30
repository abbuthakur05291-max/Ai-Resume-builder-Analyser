CREATE DATABASE IF NOT EXISTS ai_resume_builder
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE ai_resume_builder;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    is_admin BOOLEAN NOT NULL DEFAULT FALSE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_users_email (email)
);

CREATE TABLE IF NOT EXISTS resumes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    address VARCHAR(255),
    career_objective TEXT,
    skills TEXT,
    education TEXT,
    experience TEXT,
    projects TEXT,
    certifications TEXT,
    languages TEXT,
    achievements TEXT,
    template VARCHAR(30) NOT NULL DEFAULT 'professional',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_resumes_user_id (user_id),
    CONSTRAINT fk_resumes_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

INSERT INTO users (full_name, email, password_hash, is_admin)
SELECT
    'Project Admin',
    'admin@resumeai.local',
    'pbkdf2:sha256:260000$bcaadmin$38458a0253ef8d6b2bcc36ce09d057eb72f4fa9c7291dfe9ee764362a0b28918',
    TRUE
WHERE NOT EXISTS (
    SELECT 1 FROM users WHERE email = 'admin@resumeai.local'
);
