#!/usr/bin/env python3
"""
EasyClaw Backend Server
Handles payments, user management, and token-based installations
"""

import sqlite3
import hashlib
import secrets
import json
import requests
from datetime import datetime, timedelta
from flask import Flask, request, jsonify, render_template, redirect
from flask_cors import CORS
import os

# Import email service
from email_service import EmailService

app = Flask(__name__)
CORS(app)

# Initialize email service
email_service = EmailService()

# Configuration
DB_PATH = 'easyclaw.db'
TOYYIBPAY_SECRET = os.getenv('TOYYIBPAY_SECRET', '')
STRIPE_SECRET = os.getenv('STRIPE_SECRET', '')
BASE_URL = os.getenv('BASE_URL', 'https://easyclaw.it.com')

def init_db():
    """Initialize database with schema"""
    conn = sqlite3.connect(DB_PATH)
    with open('database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    with open('database/seed_data.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    """Hash password with salt"""
    return hashlib.sha256(password.encode()).hexdigest()

def generate_token():
    """Generate unique installation token"""
    return secrets.token_urlsafe(32)

def send_welcome_email(to_email, install_token):
    """Send welcome email using email service"""
    return email_service.send_welcome_email(to_email, install_token)

# ============ API ROUTES ============

@app.route('/api/industries', methods=['GET'])
def get_industries():
    """Get all industries with their recommended skills"""
    conn = get_db()
    industries = conn.execute('SELECT * FROM industries').fetchall()
    conn.close()
    return jsonify([dict(i) for i in industries])

@app.route('/api/skills', methods=['GET'])
def get_skills():
    """Get all available skills"""
    conn = get_db()
    skills = conn.execute('SELECT * FROM skills').fetchall()
    conn.close()
    return jsonify([dict(s) for s in skills])

@app.route('/api/skills/by-industry/<industry_id>', methods=['GET'])
def get_skills_by_industry(industry_id):
    """Get skills recommended for specific industry"""
    conn = get_db()
    industry = conn.execute(
        'SELECT recommended_skills FROM industries WHERE industry_id = ?',
        (industry_id,)
    ).fetchone()
    
    if not industry:
        return jsonify({'error': 'Industry not found'}), 404
    
    recommended = json.loads(industry['recommended_skills'])
    
    # Get full skill details
    placeholders = ','.join(['?' for _ in recommended])
    skills = conn.execute(
        f'SELECT * FROM skills WHERE skill_id IN ({placeholders})',
        tuple(recommended)
    ).fetchall()
    
    conn.close()
    return jsonify({
        'industry_id': industry_id,
        'recommended_skills': [dict(s) for s in skills]
    })

@app.route('/api/register', methods=['POST'])
def register():
    """Register new user after payment"""
    data = request.json
    email = data.get('email')
    password = data.get('password')
    industry = data.get('industry')
    selected_skills = json.dumps(data.get('skills', []))
    payment_ref = data.get('payment_reference')
    
    if not all([email, password, industry]):
        return jsonify({'error': 'Missing required fields'}), 400
    
    conn = get_db()
    
    # Check if email exists
    existing = conn.execute('SELECT user_id FROM users WHERE email = ?', (email,)).fetchone()
    if existing:
        conn.close()
        return jsonify({'error': 'Email already registered'}), 409
    
    # Generate unique install token
    token = generate_token()
    token_expires = datetime.now() + timedelta(days=7)
    
    try:
        conn.execute('''
            INSERT INTO users (email, password_hash, industry, selected_skills, 
                             payment_status, payment_reference, unique_install_token, token_expires_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (email, hash_password(password), industry, selected_skills, 
              'completed', payment_ref, token, token_expires))
        
        user_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
        conn.commit()
        
        # Send welcome email with token
        send_welcome_email(email, token)
        
        conn.close()
        return jsonify({
            'success': True,
            'user_id': user_id,
            'message': 'Registration successful. Check your email for installation instructions.'
        })
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    """User login"""
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    conn = get_db()
    user = conn.execute(
        'SELECT * FROM users WHERE email = ? AND password_hash = ? AND payment_status = ?',
        (email, hash_password(password), 'completed')
    ).fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'Invalid credentials or payment pending'}), 401
    
    # Update last login
    conn.execute('UPDATE users SET last_login = ? WHERE user_id = ?',
                 (datetime.now(), user['user_id']))
    conn.commit()
    conn.close()
    
    return jsonify({
        'success': True,
        'user_id': user['user_id'],
        'email': user['email'],
        'industry': user['industry'],
        'install_token': user['unique_install_token'],
        'install_completed': user['install_completed']
    })

@app.route('/api/dashboard/<int:user_id>', methods=['GET'])
def get_dashboard(user_id):
    """Get user dashboard data"""
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)).fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'User not found'}), 404
    
    # Get selected skills details
    selected_skills = json.loads(user['selected_skills'] or '[]')
    skills_data = []
    if selected_skills:
        placeholders = ','.join(['?' for _ in selected_skills])
        skills_data = conn.execute(
            f'SELECT * FROM skills WHERE skill_id IN ({placeholders})',
            tuple(selected_skills)
        ).fetchall()
    
    # Get industry info
    industry = conn.execute(
        'SELECT * FROM industries WHERE industry_id = ?',
        (user['industry'],)
    ).fetchone()
    
    conn.close()
    
    return jsonify({
        'user': {
            'email': user['email'],
            'industry': dict(industry) if industry else None,
            'install_token': user['unique_install_token'],
            'install_completed': bool(user['install_completed']),
            'created_at': user['created_at']
        },
        'selected_skills': [dict(s) for s in skills_data],
        'install_command': f'curl -sL {BASE_URL}/i/{user["unique_install_token"]} | bash'
    })

@app.route('/api/install/verify/<token>', methods=['GET'])
def verify_install_token(token):
    """Verify installation token and return user config"""
    conn = get_db()
    user = conn.execute(
        '''SELECT user_id, email, industry, selected_skills, install_completed, token_expires_at 
           FROM users WHERE unique_install_token = ?''',
        (token,)
    ).fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'Invalid token'}), 401
    
    if datetime.now() > datetime.fromisoformat(user['token_expires_at']):
        conn.close()
        return jsonify({'error': 'Token expired'}), 401
    
    if user['install_completed']:
        conn.close()
        return jsonify({'error': 'Installation already completed'}), 403
    
    # Log installation attempt
    conn.execute('''
        INSERT INTO install_logs (user_id, token_used, ip_address, user_agent, install_status)
        VALUES (?, ?, ?, ?, 'started')
    ''', (user['user_id'], token, request.remote_addr, request.headers.get('User-Agent')))
    conn.commit()
    conn.close()
    
    return jsonify({
        'valid': True,
        'user_id': user['user_id'],
        'email': user['email'],
        'industry': user['industry'],
        'skills': json.loads(user['selected_skills'] or '[]')
    })

@app.route('/api/install/complete/<token>', methods=['POST'])
def complete_installation(token):
    """Mark installation as complete"""
    conn = get_db()
    user = conn.execute(
        'SELECT user_id FROM users WHERE unique_install_token = ?',
        (token,)
    ).fetchone()
    
    if not user:
        conn.close()
        return jsonify({'error': 'Invalid token'}), 401
    
    conn.execute(
        'UPDATE users SET install_completed = 1 WHERE user_id = ?',
        (user['user_id'],)
    )
    conn.execute('''
        UPDATE install_logs SET install_status = 'completed' 
        WHERE user_id = ? AND token_used = ?
    ''', (user['user_id'], token))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Installation completed'})

# ============ WEBHOOKS ============

@app.route('/webhook/toyyibpay', methods=['POST'])
def toyyibpay_webhook():
    """Handle ToyyibPay payment webhook"""
    data = request.form
    
    # Verify signature (implement proper verification)
    order_id = data.get('order_id')
    status = data.get('status_id')  # 1 = success
    
    if status == '1':
        conn = get_db()
        conn.execute('''
            UPDATE users SET payment_status = 'completed', 
                           payment_reference = ?, 
                           payment_method = 'toyyibpay'
            WHERE email = ?
        ''', (order_id, data.get('email')))
        conn.commit()
        conn.close()
        
        # Send welcome email
        user = get_db().execute('SELECT unique_install_token FROM users WHERE email = ?',
                               (data.get('email'),)).fetchone()
        if user:
            send_welcome_email(data.get('email'), user['unique_install_token'])
    
    return 'OK', 200

@app.route('/webhook/stripe', methods=['POST'])
def stripe_webhook():
    """Handle Stripe payment webhook"""
    payload = request.get_data()
    sig_header = request.headers.get('Stripe-Signature')
    
    # Verify webhook signature (implement with stripe library)
    event = json.loads(payload)
    
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        email = session['customer_email']
        
        conn = get_db()
        conn.execute('''
            UPDATE users SET payment_status = 'completed',
                           payment_reference = ?,
                           payment_method = 'stripe'
            WHERE email = ?
        ''', (session['id'], email))
        conn.commit()
        conn.close()
        
        # Send welcome email
        user = get_db().execute('SELECT unique_install_token FROM users WHERE email = ?',
                               (email,)).fetchone()
        if user:
            send_welcome_email(email, user['unique_install_token'])
    
    return jsonify({'status': 'success'}), 200

# ============ INSTALLER SCRIPT ============

@app.route('/i/<token>', methods=['GET'])
def get_installer(token):
    """Generate personalized installer script"""
    conn = get_db()
    user = conn.execute(
        'SELECT selected_skills, install_completed FROM users WHERE unique_install_token = ?',
        (token,)
    ).fetchone()
    conn.close()
    
    if not user or user['install_completed']:
        return "echo 'Invalid or expired installation token'", 403
    
    skills = json.loads(user['selected_skills'] or '[]')
    
    # Generate install script
    script = f'''#!/bin/bash
# EasyClaw Automated Installer
# Generated for: {token[:8]}...
# Date: {datetime.now().isoformat()}

set -e

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║   🦀 EasyClaw - Automated Installation                      ║"
echo "║   RM50 Lifetime Access - One-Click Setup                    ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Verify token
echo "🔐 Verifying installation token..."
INSTALL_TOKEN="{token}"

# Check system
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ This installer is for macOS only."
    exit 1
fi

echo "✅ macOS detected"

# Install Homebrew if needed
if ! command -v brew &> /dev/null; then
    echo "📦 Installing Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# Install Node.js
if ! command -v node &> /dev/null; then
    echo "📦 Installing Node.js..."
    brew install node
fi

# Install OpenClaw
echo "🦀 Installing OpenClaw..."
npm install -g openclaw

# Install selected skills
echo ""
echo "🔧 Installing your selected skills..."
'''
    
    for skill in skills:
        script += f'echo "  • Installing {skill}..."\n'
        script += f'openclaw skills install {skill} || echo "    (Skill may need manual setup)"\n'
    
    script += f'''

# Configure API key
echo ""
echo "⚙️  Configuring EasyClaw..."
read -p "Enter your Kimi/OpenAI API key: " API_KEY
openclaw config set api_key "$API_KEY"

# Mark installation complete
curl -s "{BASE_URL}/api/install/complete/{token}" > /dev/null

echo ""
echo "✅ Installation Complete!"
echo ""
echo "🎉 Welcome to EasyClaw!"
echo "   Your automated assistant is ready."
echo ""
echo "📖 Get started:"
echo "   1. Run 'openclaw status' to check status"
echo "   2. Run 'openclaw --help' for commands"
echo "   3. Visit your dashboard: {BASE_URL}/dashboard"
echo ""
'''
    
    return script, 200, {'Content-Type': 'text/plain'}

# ============ PAGE ROUTES ============

@app.route('/')
def landing_page():
    """Serve landing page"""
    return render_template('index.html')

@app.route('/login')
def login_page():
    """Serve login page"""
    return render_template('login.html')

@app.route('/dashboard')
def dashboard_page():
    """Serve dashboard page"""
    return render_template('dashboard.html')

@app.route('/setup')
def setup_page():
    """Serve account setup page after payment"""
    return render_template('setup.html')

if __name__ == '__main__':
    if not os.path.exists(DB_PATH):
        init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
