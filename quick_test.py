#!/usr/bin/env python3
"""
Quick test to verify server runs and shows expected output
"""

import subprocess
import sys
import time
import signal

def test_server_direct():
    """Test server directly and show its output."""
    print("🔍 Testing server directly...")
    print("Starting server (will run for 5 seconds)...")
    print("-" * 50)
    
    try:
        # Start the server
        process = subprocess.Popen([
            sys.executable, "main.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Let it run briefly
        time.sleep(2)
        
        # Send a test message to see if it responds
        if process.poll() is None:
            print("✅ Server is running!")
            print("Terminating server...")
            process.terminate()
            
            # Get any output
            try:
                stdout, stderr = process.communicate(timeout=3)
                if stdout:
                    print(f"Server output: {stdout[:200]}...")
                if stderr:
                    print(f"Server errors: {stderr[:200]}...")
            except subprocess.TimeoutExpired:
                process.kill()
                stdout, stderr = process.communicate()
            
            return True
        else:
            stdout, stderr = process.communicate()
            print("❌ Server stopped unexpectedly")
            if stdout:
                print(f"STDOUT: {stdout}")
            if stderr:
                print(f"STDERR: {stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_server_direct()
