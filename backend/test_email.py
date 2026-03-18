#!/usr/bin/env python3
"""
Test EasyClaw Email Configuration
Run this to verify email settings work
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from email_service import EmailService

def test_email_config():
    """Test email configuration"""
    print("="*60)
    print("📧 EasyClaw Email Configuration Test")
    print("="*60)
    print()
    
    # Check environment variables
    provider = os.getenv('EMAIL_PROVIDER', 'console')
    print(f"Email Provider: {provider}")
    print()
    
    if provider == 'smtp':
        print("SMTP Configuration:")
        print(f"  Server: {os.getenv('SMTP_SERVER', 'NOT SET')}")
        print(f"  Port: {os.getenv('SMTP_PORT', 'NOT SET')}")
        print(f"  User: {os.getenv('SMTP_USER', 'NOT SET')}")
        print(f"  Password: {'*****' if os.getenv('SMTP_PASS') else 'NOT SET'}")
        
    elif provider == 'resend':
        print("Resend Configuration:")
        print(f"  API Key: {'*****' if os.getenv('RESEND_API_KEY') else 'NOT SET'}")
        
    elif provider == 'mailgun':
        print("Mailgun Configuration:")
        print(f"  API Key: {'*****' if os.getenv('MAILGUN_API_KEY') else 'NOT SET'}")
        print(f"  Domain: {os.getenv('MAILGUN_DOMAIN', 'NOT SET')}")
        
    else:
        print("Console Mode (development - emails logged to terminal)")
    
    print()
    print(f"From: {os.getenv('EMAIL_FROM_NAME', 'EasyClaw')} <{os.getenv('EMAIL_FROM', 'noreply@easyclaw.it.com')}>")
    print()
    
    # Send test email
    print("="*60)
    print("Sending Test Email...")
    print("="*60)
    print()
    
    email = EmailService()
    
    # Get recipient
    recipient = input("Enter test email address (or press Enter to skip): ").strip()
    
    if recipient:
        success = email.send_welcome_email(
            to_email=recipient,
            install_token="TEST_TOKEN_12345"
        )
        
        print()
        if success:
            print("✅ Test email sent successfully!")
        else:
            print("❌ Failed to send test email")
            print("Check configuration and try again")
    else:
        print("Skipped - no recipient provided")
    
    print()
    print("="*60)
    print("Configuration test complete!")
    print("="*60)

if __name__ == '__main__':
    test_email_config()
