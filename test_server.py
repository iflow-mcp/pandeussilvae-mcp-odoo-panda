#!/usr/bin/env python3
"""
Test script to check if MCP server can list tools without Odoo connection.
"""
import asyncio
import json
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from odoo_mcp.core.mcp_server import OdooMCPServer, ClientInfo
from odoo_mcp.performance.caching import initialize_cache_manager

async def test_list_tools():
    """Test if server can list tools."""
    config = {
        "protocol": "xmlrpc",
        "connection_type": "stdio",
        "odoo_url": "http://localhost:8069",
        "database": "test",
        "username": "admin",
        "api_key": "admin",
        "requests_per_minute": 120,
        "rate_limit_max_wait_seconds": 5,
        "pool_size": 5,
        "timeout": 30,
        "session_timeout_minutes": 60,
        "logging": {
            "level": "INFO",
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        }
    }

    try:
        # Initialize cache manager
        initialize_cache_manager(config)

        # Create server instance
        server = OdooMCPServer(config)

        # Initialize server
        client_info = ClientInfo()
        await server.initialize(client_info)

        # List tools
        tools = await server.list_tools()

        print(f"✅ Successfully listed {len(tools)} tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")

        return True, len(tools)

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False, 0

if __name__ == "__main__":
    success, tool_count = asyncio.run(test_list_tools())
    if success and tool_count > 0:
        print(f"\n✅ Test passed! Server has {tool_count} tools.")
        sys.exit(0)
    else:
        print("\n❌ Test failed!")
        sys.exit(1)