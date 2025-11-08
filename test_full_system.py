#!/usr/bin/env python
"""
Test the full AI Chat Portal system
"""
import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_system():
    print("Testing AI Chat Portal System...")
    print("=" * 50)
    
    try:
        # Test 1: List conversations
        print("1. Testing conversation list...")
        response = requests.get(f"{BASE_URL}/conversations/")
        if response.status_code == 200:
            conversations = response.json()
            print(f"   [OK] Found {len(conversations)} conversations")
            for conv in conversations[:2]:  # Show first 2
                print(f"   - {conv['title']} ({conv['status']})")
        else:
            print(f"   [ERROR] Status: {response.status_code}")
            return False
        
        # Test 2: Get specific conversation
        print("\n2. Testing conversation details...")
        if conversations:
            conv_id = conversations[0]['id']
            response = requests.get(f"{BASE_URL}/conversations/{conv_id}/")
            if response.status_code == 200:
                conv_detail = response.json()
                print(f"   [OK] Conversation '{conv_detail['title']}'")
                print(f"   - Messages: {len(conv_detail['messages'])}")
                print(f"   - Status: {conv_detail['status']}")
            else:
                print(f"   [ERROR] Status: {response.status_code}")
                return False
        
        # Test 3: Create new conversation
        print("\n3. Testing conversation creation...")
        new_conv_data = {
            "title": "API Test Conversation"
        }
        response = requests.post(f"{BASE_URL}/conversations/", json=new_conv_data)
        if response.status_code == 201:
            new_conv = response.json()
            print(f"   [OK] Created conversation ID: {new_conv['id']}")
            test_conv_id = new_conv['id']
        else:
            print(f"   [ERROR] Status: {response.status_code}")
            return False
        
        # Test 4: Send message
        print("\n4. Testing message sending...")
        message_data = {
            "content": "Hello, this is a test message from the API!",
            "sender": "user"
        }
        response = requests.post(f"{BASE_URL}/conversations/{test_conv_id}/messages/", json=message_data)
        if response.status_code == 201:
            message_response = response.json()
            print(f"   [OK] Message sent successfully")
            if message_response.get('ai_response'):
                print(f"   [OK] AI responded: {message_response['ai_response']['content'][:50]}...")
        else:
            print(f"   [ERROR] Status: {response.status_code}")
            return False
        
        # Test 5: End conversation
        print("\n5. Testing conversation ending...")
        response = requests.post(f"{BASE_URL}/conversations/{test_conv_id}/end/")
        if response.status_code == 200:
            end_response = response.json()
            print(f"   [OK] Conversation ended")
            print(f"   - Summary: {end_response['summary']}")
        else:
            print(f"   [ERROR] Status: {response.status_code}")
            return False
        
        print("\n" + "=" * 50)
        print("[SUCCESS] All API tests passed!")
        print("\nNext steps:")
        print("1. Open http://localhost:3000 in your browser")
        print("2. Explore the demo conversations")
        print("3. Create new conversations and chat with AI")
        print("4. Test the search functionality")
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to backend server!")
        print("Make sure Django server is running: python manage.py runserver")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

if __name__ == "__main__":
    test_system()