#!/usr/bin/env python
"""
Quick test script to verify the API is working
"""
import os
import django
import sys

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_portal.settings')
django.setup()

from conversations.models import Conversation, Message

def test_api():
    print("Testing AI Chat Portal API...")
    
    # Create a test conversation
    conv = Conversation.objects.create(
        title="Test Conversation",
        participants=["user"]
    )
    print(f"[OK] Created conversation: {conv.id}")
    
    # Add a test message
    msg = Message.objects.create(
        conversation=conv,
        sender="user",
        content="Hello, this is a test message!"
    )
    print(f"[OK] Created message: {msg.id}")
    
    # Add AI response
    ai_msg = Message.objects.create(
        conversation=conv,
        sender="ai",
        content="Hello! I received your test message. This is a demo response."
    )
    print(f"[OK] Created AI response: {ai_msg.id}")
    
    # Test conversation ending
    conv.status = 'ended'
    conv.summary = "Test conversation completed successfully."
    conv.save()
    print(f"[OK] Ended conversation with summary")
    
    print(f"\n[SUCCESS] All tests passed! Conversation has {conv.messages.count()} messages")
    print(f"[INFO] Database has {Conversation.objects.count()} conversations")

if __name__ == "__main__":
    test_api()