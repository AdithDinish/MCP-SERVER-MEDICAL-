#!/usr/bin/env python3
"""
Test script to verify the MCP server is working correctly.
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    print("🔍 Checking dependencies...")
    
    try:
        from mcp.server.fastmcp import FastMCP
        print("✅ mcp is installed")
        return True
    except ImportError:
        print("❌ mcp not installed. Run: pip install mcp")
        return False

def test_server_syntax():
    """Test if the server has valid Python syntax."""
    print("🔍 Testing server syntax...")
    
    try:
        # Try to compile the main.py file
        with open('main.py', 'r') as f:
            code = f.read()
        
        compile(code, 'main.py', 'exec')
        print("✅ Server syntax is valid!")
        return True
        
    except SyntaxError as e:
        print(f"❌ Syntax error in main.py: {e}")
        return False
    except Exception as e:
        print(f"❌ Error checking syntax: {e}")
        return False

def test_server_startup():
    """Test if the server starts without errors."""
    print("🔍 Testing server startup...")
    
    try:
        # Run the server for a few seconds to check for startup errors
        process = subprocess.Popen([
            sys.executable, "main.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        # Give it time to start up
        time.sleep(3)
        
        # Check if it's still running (no immediate crash)
        if process.poll() is None:
            print("✅ Server started successfully!")
            process.terminate()
            process.wait()
            return True
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Server failed to start:")
            if stdout:
                print(f"STDOUT: {stdout}")
            if stderr:
                print(f"STDERR: {stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error testing server: {e}")
        return False

def main():
    print("🚀 Testing Medical MCP Server")
    print("=" * 50)
    print(f"📁 Working directory: {os.getcwd()}")
    print()
    
    # Check if main.py exists
    if not os.path.exists('main.py'):
        print("❌ main.py not found in current directory")
        return False
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Dependencies missing. Install with:")
        print("pip install mcp")
        return False
    
    # Test syntax
    if not test_server_syntax():
        print("\n❌ Fix syntax errors and try again.")
        return False
    
    # Test server startup
    if not test_server_startup():
        print("\n❌ Server startup failed. Check the error messages above.")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 ALL TESTS PASSED!")
    print("\nYour MCP server is ready for testing!")
    print("\nNext steps:")
    print("1. Install MCP inspector:")
    print("   npm install -g @modelcontextprotocol/inspector")
    print()
    print("2. Run the inspector with your server:")
    print("   npx @modelcontextprotocol/inspector python main.py")
    print()
    print("3. Test these in the inspector:")
    print("   📋 Tools:")
    print("   - drug_discovery_data")
    print("   - search_drugs_by_indication")
    print()
    print("   📄 Resources:")
    print("   - drug-discovery-db")
    print()
    print("   💬 Prompts:")
    print("   - drug-info")
    print()
    print("4. Example test calls:")
    print("   drug_discovery_data: {'drug_name': 'aspirin'}")
    print("   search_drugs_by_indication: {'indication': 'pain'}")
    
    return True

if __name__ == "__main__":
    main()
