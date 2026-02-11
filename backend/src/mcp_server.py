# backend/src/mcp_server.py
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

class MCPServer:
    def __init__(self):
        self.tools = []
        log.info("MCP Server initialized. No tools registered yet.")

    def register_tool(self, tool):
        self.tools.append(tool)
        log.info(f"Tool registered: {tool.__class__.__name__}")

    def get_available_tools(self):
        return self.tools

# Example of how it might be used
mcp_server = MCPServer()

if __name__ == "__main__":
    # This is a basic placeholder. Real MCP SDK integration would involve more.
    print("MCP Server setup is ready.")
    print(f"Available tools: {mcp_server.get_available_tools()}")
