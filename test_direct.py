#!/usr/bin/env python3
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from mcp.server.fastmcp import FastMCP
    print("FastMCP import: SUCCESS", file=sys.stderr)
    
    app = FastMCP("Medical")
    print("FastMCP initialization: SUCCESS", file=sys.stderr)
    
    # Try to run with stdio
    app.run(transport='stdio')
    
except Exception as e:
    print(f"ERROR: {e}", file=sys.stderr)
    import traceback
    traceback.print_exc(file=sys.stderr)
    sys.exit(1)
