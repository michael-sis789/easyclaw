# EasyClaw Email Setup Guide
# Configure SMTP for transactional emails

## Option 1: Gmail SMTP (Recommended for Testing)

### Setup Steps:

1. **Enable 2-Factor Authentication** on your Gmail account
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification

2. **Generate App Password**
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" as app, "Other" as device
   - Name it "EasyClaw"
   - Copy the 16-character password

3. **Configure Environment Variables**
   ```bash
   export SMTP_SERVER=smtp.gmail.com
   export SMTP_PORT=587
   export SMTP_USER=your-email@gmail.com
   export SMTP_PASS=your-app-password
   export EMAIL_FROM=EasyClaw <your-email@gmail.com>
   export EMAIL_FROM_NAME=EasyClaw
   ```

---

## Option 2: Resend.com (Recommended for Production)

### Why Resend?
- Free tier: 3,000 emails/month
- Great deliverability
- Easy API integration
- Malaysian friendly

### Setup Steps:

1. **Sign up** at https://resend.com
2. **Verify your domain** (easyclaw.it.com)
3. **Get API Key** from dashboard
4. **Configure**:
   ```bash
   export EMAIL_PROVIDER=resend
   export RESEND_API_KEY=re_xxxxxxxxxxxxxxxx
   export EMAIL_FROM=support@easyclaw.it.com
   export EMAIL_FROM_NAME=EasyClaw
   ```

---

## Option 3: Mailgun (Enterprise)

### Setup:
```bash
export EMAIL_PROVIDER=mailgun
export MAILGUN_API_KEY=key-xxxxxxxx
export MAILGUN_DOMAIN=easyclaw.it.com
export EMAIL_FROM=support@easyclaw.it.com
```

---

## Email Templates

The system sends these emails automatically:

### 1. Welcome Email (After Payment)
- Subject: "🦀 Welcome to EasyClaw! Your Installation is Ready"
- Contains: Installation token, setup instructions
- Trigger: Payment webhook confirmation

### 2. Installation Complete
- Subject: "✅ EasyClaw Installation Successful"
- Contains: Dashboard link, next steps
- Trigger: install.sh completion

### 3. Password Reset
- Subject: "🔐 Password Reset Request"
- Contains: Reset link (expires in 1 hour)
- Trigger: User request

### 4. API Usage Alert
- Subject: "⚠️ API Usage Alert - 80% Quota Reached"
- Contains: Usage stats, upgrade options
- Trigger: When usage exceeds 80%

### 5. Referral Success
- Subject: "🎉 You Earned 1,000 EC Points!"
- Contains: Referrer info, points balance
- Trigger: New referral signup

---

## Testing Email Configuration

Run this test after setup:

```bash
python3 backend/test_email.py
```

This will send a test email to verify configuration.

---

## Local Development (Without Real Email)

For local testing, emails are logged to console instead of sent:

```python
# In backend/server.py, set:
EMAIL_MODE = "console"  # Options: "smtp", "resend", "mailgun", "console"
```

Check console output for email content.
