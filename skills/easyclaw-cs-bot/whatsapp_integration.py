#!/usr/bin/env python3
"""
EasyClaw WhatsApp CS Bot Integration
Connects cs_bot.py to WhatsApp gateway
"""

import sys
import os
import json
import requests
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cs_bot import EasyClawCSBot

class WhatsAppCSBot:
    """
    WhatsApp integration for EasyClaw CS Bot
    """
    
    def __init__(self, gateway_url="http://localhost:8080"):
        self.gateway_url = gateway_url
        self.cs_bot = EasyClawCSBot()
        self.webhook_secret = os.getenv('WHATSAPP_WEBHOOK_SECRET', '')
        
    def handle_incoming_message(self, data: dict) -> dict:
        """
        Handle incoming WhatsApp message
        
        Expected data format:
        {
            "message_id": "xxx",
            "from": "+60123456789",
            "text": "How much does it cost?",
            "timestamp": "2026-03-18T10:00:00Z"
        }
        """
        try:
            # Extract message info
            sender = data.get('from', '')
            message_text = data.get('text', '')
            message_id = data.get('message_id', '')
            
            if not message_text:
                return {"status": "ignored", "reason": "no_text"}
            
            # Generate response using CS bot
            response_text = self.cs_bot.handle_message(
                message=message_text,
                user_id=sender,
                platform='whatsapp'
            )
            
            # Send response back via WhatsApp gateway
            self.send_whatsapp_message(sender, response_text)
            
            return {
                "status": "success",
                "message_id": message_id,
                "response_sent": True
            }
            
        except Exception as e:
            print(f"Error handling message: {e}")
            return {"status": "error", "error": str(e)}
    
    def send_whatsapp_message(self, to: str, text: str) -> bool:
        """
        Send message via WhatsApp gateway
        """
        try:
            # This would integrate with your WhatsApp gateway
            # For now, using OpenClaw message tool format
            payload = {
                "action": "send",
                "to": to,
                "message": text
            }
            
            # In production, this would call your WhatsApp gateway
            # response = requests.post(
            #     f"{self.gateway_url}/api/send",
            #     json=payload,
            #     headers={"Authorization": f"Bearer {self.webhook_secret}"}
            # )
            
            print(f"[WhatsApp → {to}]: {text[:100]}...")
            return True
            
        except Exception as e:
            print(f"Error sending message: {e}")
            return False
    
    def should_respond(self, message_text: str, group_context: bool = False) -> bool:
        """
        Determine if bot should respond to message
        """
        text_lower = message_text.lower()
        
        # Always respond to direct mentions
        if '@easyclaw' in text_lower or '@bot' in text_lower:
            return True
        
        # In groups, only respond to mentions
        if group_context:
            return False
        
        # In DMs, respond to all messages
        return True
    
    def get_supported_keywords(self) -> list:
        """
        Get list of keywords the bot can respond to
        """
        keywords = []
        for category, data in self.cs_bot.knowledge_base.items():
            keywords.extend(data['keywords'])
        return list(set(keywords))


# Webhook handler for integration
def webhook_handler(request_data: dict) -> dict:
    """
    Main webhook entry point
    This would be called by your WhatsApp gateway when a message arrives
    """
    bot = WhatsAppCSBot()
    return bot.handle_incoming_message(request_data)


# Testing
if __name__ == '__main__':
    bot = WhatsAppCSBot()
    
    # Test messages
    test_messages = [
        {
            "message_id": "test1",
            "from": "+60123456789",
            "text": "How much does EasyClaw cost?",
            "timestamp": datetime.now().isoformat()
        },
        {
            "message_id": "test2",
            "from": "+60123456788",
            "text": "多少钱？",
            "timestamp": datetime.now().isoformat()
        },
        {
            "message_id": "test3",
            "from": "+60123456787",
            "text": "Installation failed, help!",
            "timestamp": datetime.now().isoformat()
        }
    ]
    
    print("Testing WhatsApp CS Bot...\n")
    for msg in test_messages:
        print(f"Incoming: {msg['text']}")
        result = bot.handle_incoming_message(msg)
        print(f"Result: {result}")
        print("-" * 50)
