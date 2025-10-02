#!/usr/bin/env python3
"""
Simple MCP client to test our server directly
"""

import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_mcp_server():
    """Test our MCP server with a simple client."""
    print("🧪 Testing MCP Server with Client")
    print("=" * 40)
    
    # Server parameters
    server_params = StdioServerParameters(
        command="python",
        args=["main.py"]
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # Initialize
                print("🔌 Initializing session...")
                await session.initialize()
                print("✅ Session initialized!")
                
                # List tools
                print("\n📋 Listing tools...")
                tools = await session.list_tools()
                print(f"Found {len(tools)} tools:")
                for tool in tools:
                    print(f"  - {tool.name}: {tool.description}")
                
                # List resources  
                print("\n📄 Listing resources...")
                resources = await session.list_resources()
                print(f"Found {len(resources)} resources:")
                for resource in resources:
                    print(f"  - {resource.uri}: {resource.name}")
                
                # List prompts
                print("\n💬 Listing prompts...")
                prompts = await session.list_prompts()
                print(f"Found {len(prompts)} prompts:")
                for prompt in prompts:
                    print(f"  - {prompt.name}: {prompt.description}")
                
                # Test a tool call
                print("\n🔧 Testing tool call...")
                try:
                    result = await session.call_tool("drug_discovery_data", {"drug_name": "aspirin"})
                    print("✅ Tool call successful!")
                    print(f"Result: {json.dumps(result.content[0].text[:100])}...")
                except Exception as e:
                    print(f"❌ Tool call failed: {e}")
                
                print("\n🎉 All tests completed!")
                
    except Exception as e:
        print(f"❌ Error testing server: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_mcp_server())
