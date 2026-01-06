"""
Unit Tests for Translation Service
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.services.translator import translate_text

def test_basic_translation():
    """Test basic translation functionality"""
    try:
        result = translate_text("Hello", "en", "es")
        print(f"✓ Basic translation test passed: 'Hello' -> '{result}'")
        return True
    except Exception as e:
        print(f"✗ Basic translation test failed: {str(e)}")
        return False

def test_empty_text():
    """Test translation with empty text"""
    try:
        result = translate_text("", "en", "es")
        if result == "":
            print("✓ Empty text test passed")
            return True
        else:
            print("✗ Empty text test failed: Expected empty string")
            return False
    except Exception as e:
        print(f"✗ Empty text test failed: {str(e)}")
        return False

def test_long_text():
    """Test translation with longer text"""
    try:
        long_text = "This is a longer text to test the translation service with multiple words and sentences."
        result = translate_text(long_text, "en", "fr")
        print(f"✓ Long text translation test passed")
        print(f"  Original: {long_text}")
        print(f"  Translated: {result}")
        return True
    except Exception as e:
        print(f"✗ Long text translation test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("Running Translation Service Tests...\n")
    
    tests = [
        test_basic_translation,
        test_empty_text,
        test_long_text
    ]
    
    passed = sum(1 for test in tests if test())
    total = len(tests)
    
    print(f"\n{'='*50}")
    print(f"Test Results: {passed}/{total} tests passed")
    print(f"{'='*50}")
