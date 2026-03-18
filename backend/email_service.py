#!/usr/bin/env python3
"""
EasyClaw Email Service
Handles all transactional emails
"""

import os
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

class EmailService:
    """
    Email service for EasyClaw
    Supports: SMTP (Gmail), Resend, Mailgun, Console (dev)
    """
    
    def __init__(self):
        self.provider = os.getenv('EMAIL_PROVIDER', 'console')
        self.from_email = os.getenv('EMAIL_FROM', 'noreply@easyclaw.it.com')
        self.from_name = os.getenv('EMAIL_FROM_NAME', 'EasyClaw')
        
        # SMTP settings
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', 587))
        self.smtp_user = os.getenv('SMTP_USER', '')
        self.smtp_pass = os.getenv('SMTP_PASS', '')
        
        # API keys
        self.resend_api_key = os.getenv('RESEND_API_KEY', '')
        self.mailgun_api_key = os.getenv('MAILGUN_API_KEY', '')
        self.mailgun_domain = os.getenv('MAILGUN_DOMAIN', 'easyclaw.it.com')
    
    def send_email(self, to_email: str, subject: str, html_body: str, 
                   text_body: str = None) -> bool:
        """
        Send email using configured provider
        """
        if self.provider == 'smtp':
            return self._send_smtp(to_email, subject, html_body, text_body)
        elif self.provider == 'resend':
            return self._send_resend(to_email, subject, html_body, text_body)
        elif self.provider == 'mailgun':
            return self._send_mailgun(to_email, subject, html_body, text_body)
        else:
            return self._send_console(to_email, subject, html_body, text_body)
    
    def _send_smtp(self, to_email: str, subject: str, html_body: str, 
                   text_body: str = None) -> bool:
        """Send via SMTP (Gmail, etc.)"""
        try:
            msg = MIMEMultipart('alternative')
            msg['From'] = f"{self.from_name} <{self.from_email}>"
            msg['To'] = to_email
            msg['Subject'] = subject
            
            if text_body:
                msg.attach(MIMEText(text_body, 'plain'))
            msg.attach(MIMEText(html_body, 'html'))
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_pass)
                server.send_message(msg)
            
            print(f"✅ Email sent to {to_email} via SMTP")
            return True
            
        except Exception as e:
            print(f"❌ SMTP Error: {e}")
            return False
    
    def _send_resend(self, to_email: str, subject: str, html_body: str,
                     text_body: str = None) -> bool:
        """Send via Resend.com API"""
        try:
            headers = {
                'Authorization': f'Bearer {self.resend_api_key}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'from': f"{self.from_name} <{self.from_email}>",
                'to': to_email,
                'subject': subject,
                'html': html_body,
                'text': text_body or ''
            }
            
            response = requests.post(
                'https://api.resend.com/emails',
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                print(f"✅ Email sent to {to_email} via Resend")
                return True
            else:
                print(f"❌ Resend Error: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Resend Error: {e}")
            return False
    
    def _send_mailgun(self, to_email: str, subject: str, html_body: str,
                      text_body: str = None) -> bool:
        """Send via Mailgun API"""
        try:
            response = requests.post(
                f"https://api.mailgun.net/v3/{self.mailgun_domain}/messages",
                auth=("api", self.mailgun_api_key),
                data={
                    "from": f"{self.from_name} <{self.from_email}>",
                    "to": to_email,
                    "subject": subject,
                    "html": html_body,
                    "text": text_body or ''
                }
            )
            
            if response.status_code == 200:
                print(f"✅ Email sent to {to_email} via Mailgun")
                return True
            else:
                print(f"❌ Mailgun Error: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Mailgun Error: {e}")
            return False
    
    def _send_console(self, to_email: str, subject: str, html_body: str,
                      text_body: str = None) -> bool:
        """Log to console (for development)"""
        print("\n" + "="*60)
        print("📧 EMAIL (Console Mode - Not Sent)")
        print("="*60)
        print(f"To: {to_email}")
        print(f"From: {self.from_name} <{self.from_email}>")
        print(f"Subject: {subject}")
        print(f"Time: {datetime.now().isoformat()}")
        print("-"*60)
        print(text_body or "[HTML content]")
        print("="*60 + "\n")
        return True
    
    # ============== EMAIL TEMPLATES ==============
    
    def send_welcome_email(self, to_email: str, install_token: str):
        """Send welcome email after payment"""
        subject = "🦀 Welcome to EasyClaw! Your Installation is Ready"
        
        html_body = f'''
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; background: #1a1a2e; color: white;">
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 40px; text-align: center;">
                <h1 style="margin: 0; font-size: 32px;">🦀 EasyClaw</h1>
                <p style="margin: 10px 0 0 0; font-size: 18px;">Welcome to AI Automation!</p>
            </div>
            
            <div style="padding: 40px;">
                <h2 style="color: #667eea;">Payment Confirmed ✅</h2>
                <p>Thank you for choosing EasyClaw! Your RM50 lifetime access has been activated.</p>
                
                <div style="background: #16213e; padding: 20px; border-radius: 10px; margin: 20px 0; border-left: 4px solid #667eea;">
                    <h3 style="margin-top: 0; color: #667eea;">🔐 Your Installation Token</h3>
                    <code style="background: #0f0f23; padding: 15px; display: block; word-break: break-all; font-family: monospace; font-size: 14px;">
                        {install_token}
                    </code>
                </div>
                
                <h3 style="color: #667eea;">🚀 Quick Install (One Command)</h3>
                <div style="background: #0f0f23; padding: 20px; border-radius: 10px; font-family: monospace; color: #00ff00; overflow-x: auto;">
                    curl -sL easyclaw.it.com/i/{install_token} | bash
                </div>
                
                <h3 style="color: #667eea; margin-top: 30px;">📋 Installation Steps</h3>
                <ol style="line-height: 2;">
                    <li>Open Terminal on your Mac/Linux</li>
                    <li>Copy the command above</li>
                    <li>Paste and press Enter</li>
                    <li>Follow the prompts (~5 minutes)</li>
                    <li>Enter your API key when asked</li>
                </ol>
                
                <div style="text-align: center; margin: 30px 0;">
                    <a href="https://easyclaw.it.com/login" 
                       style="background: #667eea; color: white; padding: 15px 40px; text-decoration: none; border-radius: 5px; display: inline-block; font-weight: bold;"
                    >
                        Go to Dashboard
                    </a>
                </div>
                
                <p style="color: #888; font-size: 12px; margin-top: 30px;">
                    Token expires in 7 days. Need help? Reply to this email or WhatsApp +60xxxxxxxxx<br>
                    EasyClaw - Malaysian SME Automation Suite
                </p>
            </div>
        </div>
        '''
        
        text_body = f'''
Welcome to EasyClaw!

Payment Confirmed: RM50 Lifetime Access

Your Installation Token: {install_token}

Install Command:
curl -sL easyclaw.it.com/i/{install_token} | bash

Installation Steps:
1. Open Terminal
2. Copy the command above
3. Paste and press Enter
4. Follow prompts (~5 minutes)
5. Enter your API key

Dashboard: https://easyclaw.it.com/login

Need help? WhatsApp +60xxxxxxxxx
        '''
        
        return self.send_email(to_email, subject, html_body, text_body)
    
    def send_password_reset(self, to_email: str, reset_token: str):
        """Send password reset email"""
        subject = "🔐 Password Reset Request - EasyClaw"
        reset_link = f"https://easyclaw.it.com/reset-password?token={reset_token}"
        
        html_body = f'''
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
            <h2 style="color: #667eea;">Password Reset Request</h2>
            
            <p>You requested a password reset for your EasyClaw account.</p>
            
            <div style="background: #f0f0f0; padding: 20px; border-radius: 10px; margin: 20px 0;">
                <a href="{reset_link}" 
                   style="background: #667eea; color: white; padding: 15px 30px; text-decoration: none; border-radius: 5px; display: inline-block;"
                >
                    Reset Password
                </a>
            </div>
            
            <p style="color: #888;">Or copy this link: {reset_link}</p>
            
            <p style="color: #ff6b6b;">This link expires in 1 hour.</p>
            
            <p style="color: #888; font-size: 12px;">Didn't request this? Ignore this email.</p>
        </div>
        '''
        
        return self.send_email(to_email, subject, html_body)
    
    def send_referral_success(self, to_email: str, referred_email: str, 
                              points_earned: int, total_points: int):
        """Send referral success notification"""
        subject = "🎉 You Earned 1,000 EC Points!"
        
        html_body = f'''
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 40px; text-align: center; color: white;">
                <h1>🎉 Referral Successful!</h1>
            </div>
            
            <div style="padding: 40px; background: white;">
                <p>Great news! <strong>{referred_email}</strong> just signed up using your referral link.</p>
                
                <div style="background: #f0f0f0; padding: 30px; border-radius: 10px; text-align: center; margin: 20px 0;">
                    <p style="margin: 0; color: #888;">Points Earned</p>
                    <h2 style="margin: 10px 0; color: #667eea; font-size: 48px;">+{points_earned} EC</h2>
                    <p style="margin: 0; color: #888;">≈ RM{points_earned / 100:.2f}</p>
                </div>
                
                <p>Your total balance: <strong>{total_points} EC Points</strong></p>
                
                <p>Use EC Points for:</p>
                <ul>
                    <li>Premium skills</li>
                    <li>API service</li>
                    <li>Priority support</li>
                </ul>
                
                <div style="text-align: center; margin-top: 30px;">
                    <a href="https://easyclaw.it.com/dashboard" 
                       style="background: #667eea; color: white; padding: 15px 40px; text-decoration: none; border-radius: 5px; display: inline-block;"
                    >
                        View Dashboard
                    </a>
                </div>
            </div>
        </div>
        '''
        
        return self.send_email(to_email, subject, html_body)


# Test function
def test_email_service():
    """Test the email service"""
    print("Testing EasyClaw Email Service\n")
    
    email = EmailService()
    
    # Test welcome email
    print("1. Testing Welcome Email...")
    email.send_welcome_email(
        to_email="test@example.com",
        install_token="abc123xyz789"
    )
    
    # Test referral email
    print("\n2. Testing Referral Email...")
    email.send_referral_success(
        to_email="referrer@example.com",
        referred_email="friend@example.com",
        points_earned=1000,
        total_points=2500
    )
    
    print("\n✅ Email tests complete!")
    print(f"\nProvider: {email.provider}")
    print(f"From: {email.from_email}")


if __name__ == '__main__':
    test_email_service()
