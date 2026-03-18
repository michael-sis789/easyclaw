-- EasyClaw Extended Schema
-- Adds affiliate system, EC points, API service management

-- Affiliate system
CREATE TABLE affiliates (
    affiliate_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    referral_code TEXT UNIQUE NOT NULL,
    total_referrals INTEGER DEFAULT 0,
    ec_points_balance INTEGER DEFAULT 0, -- EC points for API service
    total_earned_points INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Referral tracking
CREATE TABLE referrals (
    referral_id INTEGER PRIMARY KEY AUTOINCREMENT,
    referrer_user_id INTEGER NOT NULL,
    referred_user_id INTEGER NOT NULL,
    ec_points_awarded INTEGER DEFAULT 1000, -- RM10 = 1000 EC points
    status TEXT DEFAULT 'completed', -- pending, completed, refunded
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (referrer_user_id) REFERENCES users(user_id),
    FOREIGN KEY (referred_user_id) REFERENCES users(user_id)
);

-- EC Points transactions
CREATE TABLE ec_points_transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    amount INTEGER NOT NULL, -- positive = earned, negative = spent
    type TEXT NOT NULL, -- referral, api_usage, refund, adjustment
    description TEXT,
    related_user_id INTEGER, -- for referral tracking
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- API Service Subscriptions
CREATE TABLE api_subscriptions (
    subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    provider TEXT NOT NULL, -- kimi, openai, anthropic
    plan_type TEXT NOT NULL, -- shared, dedicated, bring_own
    status TEXT DEFAULT 'active', -- active, paused, cancelled
    monthly_limit INTEGER, -- token limit per month
    price_per_month DECIMAL(10,2),
    ec_points_used INTEGER DEFAULT 0,
    api_key_encrypted TEXT, -- if using our proxy
    external_api_key TEXT, -- if user brings own key
    usage_this_month INTEGER DEFAULT 0,
    last_reset_date DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- API Usage tracking for billing
CREATE TABLE api_usage_detailed (
    usage_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    subscription_id INTEGER,
    provider TEXT NOT NULL,
    model TEXT NOT NULL,
    tokens_input INTEGER,
    tokens_output INTEGER,
    cost_ec_points DECIMAL(10,4),
    request_type TEXT, -- chat, completion, image, etc
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (subscription_id) REFERENCES api_subscriptions(subscription_id)
);

-- Skills categorization (Free vs Paid)
CREATE TABLE skill_categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    skill_id TEXT UNIQUE NOT NULL,
    tier TEXT NOT NULL, -- free, premium, enterprise
    base_price DECIMAL(10,2), -- for premium skills
    commission_rate DECIMAL(5,2) DEFAULT 0.20, -- 20% for marketplace
    developer_user_id INTEGER, -- if third-party developer
    approval_status TEXT DEFAULT 'pending', -- pending, approved, rejected
    security_scan_status TEXT DEFAULT 'pending', -- pending, passed, failed
    security_scan_report TEXT,
    FOREIGN KEY (skill_id) REFERENCES skills(skill_id),
    FOREIGN KEY (developer_user_id) REFERENCES users(user_id)
);

-- User purchased skills
CREATE TABLE user_skills (
    user_skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    skill_id TEXT NOT NULL,
    purchase_price DECIMAL(10,2),
    purchased_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    expiry_date DATETIME, -- NULL = lifetime
    is_active BOOLEAN DEFAULT 1,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (skill_id) REFERENCES skills(skill_id),
    UNIQUE(user_id, skill_id)
);

-- Industry workflows
CREATE TABLE industry_workflows (
    workflow_id INTEGER PRIMARY KEY AUTOINCREMENT,
    industry_id TEXT NOT NULL,
    workflow_name TEXT NOT NULL,
    workflow_name_zh TEXT,
    workflow_name_ms TEXT, -- Malay
    description TEXT,
    description_zh TEXT,
    description_ms TEXT,
    steps_json TEXT, -- JSON array of steps
    required_skills TEXT, -- JSON array
    is_template BOOLEAN DEFAULT 1,
    created_by_user_id INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (industry_id) REFERENCES industries(industry_id),
    FOREIGN KEY (created_by_user_id) REFERENCES users(user_id)
);

-- White label partners
CREATE TABLE white_label_partners (
    partner_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    company_email TEXT NOT NULL,
    domain TEXT UNIQUE,
    api_key TEXT UNIQUE,
    status TEXT DEFAULT 'pending', -- pending, approved, active, suspended
    pricing_tier TEXT DEFAULT 'standard', -- standard, premium
    monthly_fee DECIMAL(10,2) DEFAULT 500.00,
    revenue_share DECIMAL(5,2) DEFAULT 0.70, -- Partner keeps 70%
    branding_json TEXT, -- Logo, colors, etc
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    approved_at DATETIME,
    approved_by INTEGER,
    FOREIGN KEY (approved_by) REFERENCES users(user_id)
);

-- Partner customers (users under white label)
CREATE TABLE partner_customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    partner_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    revenue_share_amount DECIMAL(10,2),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (partner_id) REFERENCES white_label_partners(partner_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Indexes
CREATE INDEX idx_affiliates_user ON affiliates(user_id);
CREATE INDEX idx_affiliates_code ON affiliates(referral_code);
CREATE INDEX idx_referrals_referrer ON referrals(referrer_user_id);
CREATE INDEX idx_ec_points_user ON ec_points_transactions(user_id);
CREATE INDEX idx_api_subscriptions_user ON api_subscriptions(user_id);
CREATE INDEX idx_api_usage_user ON api_usage_detailed(user_id);
CREATE INDEX idx_skill_categories_tier ON skill_categories(tier);
CREATE INDEX idx_user_skills_user ON user_skills(user_id);
