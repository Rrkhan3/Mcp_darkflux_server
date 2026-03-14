from fastmcp import FastMCP

# सर्भर सुरु गरौँ
mcp = FastMCP("Darkflux-Server")

@mcp.tool()
def hello_darkflux() -> str:
    """Darkflux को लागि एउटा मेसेज"""
    return "नमस्ते! तपाईँको MCP सर्भर क्लाउडमा सफलतापूर्वक चलिरहेको छ।"

if __name__ == "__main__":
    mcp.run()
