#!/usr/bin/env python3
"""
Test script pour l'API Flask - TP 4 QA
"""

import requests
import json
import time

def test_api():
    """Test de l'API Flask"""
    base_url = "http://localhost:5000"
    
    print("🧪 Test de l'API Flask - TP 4 QA")
    print("=" * 50)
    
    # Test 1: Health check
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health check: OK")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test 2: Spam email
    try:
        spam_data = {"text": "Free money! Click here now!"}
        response = requests.post(f"{base_url}/predict", 
                               json=spam_data, 
                               timeout=5)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Spam test: {result['label']} (confidence: {result['confidence']:.2f})")
        else:
            print(f"❌ Spam test failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Spam test error: {e}")
    
    # Test 3: Ham email
    try:
        ham_data = {"text": "Meeting tomorrow at 3pm"}
        response = requests.post(f"{base_url}/predict", 
                               json=ham_data, 
                               timeout=5)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Ham test: {result['label']} (confidence: {result['confidence']:.2f})")
        else:
            print(f"❌ Ham test failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Ham test error: {e}")
    
    # Test 4: Empty email
    try:
        empty_data = {"text": ""}
        response = requests.post(f"{base_url}/predict", 
                               json=empty_data, 
                               timeout=5)
        if response.status_code == 400:
            print("✅ Empty email test: Correctly rejected")
        else:
            print(f"❌ Empty email test failed: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Empty email test error: {e}")
    
    print("=" * 50)
    print("🎯 Tests API terminés!")

if __name__ == "__main__":
    test_api()
