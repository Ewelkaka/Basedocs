#!/usr/bin/env python3
"""
Minimal MCP Server implementation
"""

import asyncio
import json
import sys
from typing import Any, Dict, List, Optional

class MCPServer:
    def __init__(self):
        self.tools = {}
        self.resources = {}
    def add_tool(self, name: str, description: str, handler):
        """Add a tool to the server"""
        self.tools[name] = {
            "name": name,
            "description": description,
            "handler": handler
        }
    def add_resource(self, uri: str, name: str, content: str):
        """Add a resource to the server"""
        self.resources[uri] = {
            "uri": uri,
            "name": name,
            "content": content
        }
    async def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Handle incoming MCP requests"""method = request.get("method")
        
        if method == "initialize":
            return {
        "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {
                        "tools": {"listChanged": True},
                        "resources": {"subscribe": True, "listChanged": True}
                    },
                    "serverInfo": {
                        "name": "visa-direct-server",
                        "version": "1.0.0"
                    }
                }
            }
        
        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": {
                    "tools": [
                        {
                            "name": tool["name"],
                            "description": tool["description"],
                            "inputSchema": {
                                "type": "object",
                                "properties": {},
                                "required": []
                            }
                        }
                        for tool in self.tools.values()
                    ]
                }
            }
        
        elif method == "tools/call":
            tool_name = request.get("params", {}).get("name")
            if tool_name in self.tools:
                result = await self.tools[tool_name]["handler"](request.get("params", {}))
                return {
                    "jsonrpc": "2.0",
                    "id": request.get("id"),
                    "result": {"content": [{"type": "text", "text": str(result)}]}
                }
        
        elif method == "resources/list":
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": {
                    "resources": [
                        {"uri": res["uri"], "name": res["name"]}
                        for res in self.resources.values()
                    ]
                }
            }
        
        return {
            "jsonrpc": "2.0",
            "id": request.get("id"),
            "error": {"code": -32601, "message": "Method not found"}
        }
    
    async def run(self):
        """Run the MCP server"""
        while True:
            try:
                line = await asyncio.get_event_loop().run_in_executor(None, sys.stdin.readline)
                if not line:
                    break
                
                request = json.loads(line.strip())
                response = await self.handle_request(request)
                print(json.dumps(response), flush=True)
                
            except json.JSONDecodeError:
                continue
            except Exception as e:
                error_response = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32603, "message": str(e)}
                }
                print(json.dumps(error_response), flush=True)

async def visa_payment_tool(params):
    """Example Visa Direct payment tool"""
    return f"Payment processed: {params}"

def main():
    server = MCPServer()
    server.add_tool("visa_payment", "Process Visa Direct payment", visa_payment_tool)
    server.add_resource("visa://config", "Visa Configuration", "API configuration")
    
    asyncio.run(server.run())

if __name__ == "__main__":
    main()