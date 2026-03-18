-- EasyClaw Database Schema
-- SQLite database for user management, payments, and tokens

-- Users table
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    industry TEXT,
    selected_skills TEXT, -- JSON array of skill IDs
    payment_status TEXT DEFAULT 'pending', -- pending, completed, failed
    payment_method TEXT, -- toyyibpay, stripe
    payment_reference TEXT,
    unique_install_token TEXT UNIQUE,
    token_expires_at DATETIME,
    install_completed BOOLEAN DEFAULT 0,
    api_key_encrypted TEXT, -- Encrypted Kimi API key
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME
);

-- Skills catalog
CREATE TABLE skills (
    skill_id TEXT PRIMARY KEY,
    skill_name TEXT NOT NULL,
    category TEXT NOT NULL, -- content, finance, automation, research, media
    description TEXT NOT NULL,
    industry_tags TEXT, -- JSON array of industries this skill is for
    install_command TEXT, -- Shell command to install this skill
    config_template TEXT, -- JSON template for skill configuration
    is_premium BOOLEAN DEFAULT 0
);

-- Industry definitions
CREATE TABLE industries (
    industry_id TEXT PRIMARY KEY,
    industry_name TEXT NOT NULL,
    industry_name_zh TEXT, -- Chinese translation
    icon TEXT, -- Emoji or icon class
    description TEXT,
    recommended_skills TEXT -- JSON array of recommended skill_ids
);

-- Payment transactions
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    amount DECIMAL(10,2) DEFAULT 50.00,
    currency TEXT DEFAULT 'MYR',
    payment_method TEXT,
    external_reference TEXT,
    status TEXT DEFAULT 'pending',
    webhook_data TEXT, -- Raw webhook JSON
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    completed_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Installation logs
CREATE TABLE install_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    token_used TEXT,
    ip_address TEXT,
    user_agent TEXT,
    install_status TEXT, -- started, completed, failed
    error_message TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- API usage tracking
CREATE TABLE api_usage (
    usage_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    skill_used TEXT,
    tokens_consumed INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Indexes for performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_token ON users(unique_install_token);
CREATE INDEX idx_users_payment ON users(payment_status);
CREATE INDEX idx_payments_user ON payments(user_id);
CREATE INDEX idx_payments_ref ON payments(external_reference);
