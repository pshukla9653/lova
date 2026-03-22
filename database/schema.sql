CREATE TABLE chat_memory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role VARCHAR(20),
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_profile (
    id INT AUTO_INCREMENT PRIMARY KEY,
    key_name VARCHAR(50),
    value TEXT
);